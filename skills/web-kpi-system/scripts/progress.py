"""Record private review checkpoints. Never store access or release permissions."""

import argparse
import json
import os
import re
import sys
import tempfile
from collections import Counter
from pathlib import Path

from build_dashboard import unique_keys


def require(condition, message="Check the checkpoint fields and values."):
    if not condition:
        raise ValueError(message)


def alias(value):
    return isinstance(value, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}", value)


def review_changes(state, inventory):
    """Compare complete, scoped page and source inventories. Carry unfinished checks forward."""
    require(isinstance(inventory, dict))
    revisions = {}
    for key, entry in inventory.items():
        require(alias(key) and isinstance(entry, dict) and entry.keys() == {"version", "rules"})
        require(alias(entry["version"]) and isinstance(entry["rules"], dict))
        for rule, version in entry["rules"].items():
            require(alias(rule) and alias(version) and revisions.get(rule, version) == version,
                    "Use the same rule version everywhere it applies.")
            revisions[rule] = version

    previous = state.get("inventory", {})
    prior_rules = {key: version for item in previous.values() for key, version in item["rules"].items()}
    for key, version in revisions.items():
        current = state["rules"].get(key)
        if current and current != version:
            require(prior_rules.get(key) == current and version not in state["old_versions"].get(key, []),
                    "Reconcile the inventory with the current rule before continuing.")
    prior = state["checks"].get(7, {})
    changes = {key: state["changes"][key] for key, done in prior.items() if not done}
    affected = set()
    for key in sorted(previous.keys() | inventory.keys()):
        if previous.get(key) == inventory.get(key):
            continue
        if key not in previous:
            changes[key] = "added" if "inventory" in state else "baseline"
        else:
            changes[key] = "changed" if key in inventory else "removed"
            old = previous[key]
            if key not in inventory or inventory[key]["version"] != old["version"]:
                affected.update(old["rules"])
            else:
                affected.update(old["rules"].keys() - inventory[key]["rules"].keys())

    # Keep decisions and placed cards. A stale check must never certify a changed source.
    impacted = affected.intersection(state["connections"])
    for rule in impacted:
        if state["connections"][rule] != "blocked":
            state["connections"][rule] = "waiting"
    if impacted:
        # Retain checks tied to independent KPIs. Shared checks need fresh evidence.
        for number in (3, 4, 5):
            checks = state["checks"].get(number, {})
            for key in checks:
                if key in impacted or key not in state["connections"]:
                    checks[key] = False
    state["inactive"] = sorted((set(state["inactive"]) | prior_rules.keys()) - revisions.keys())
    state["inventory"] = inventory
    state["changes"] = changes
    state["checks"][7] = dict.fromkeys(changes, False)
    return revisions


def apply(state, update):
    require(isinstance(update, dict) and update)
    if "pageReviews" in update:
        # A preference changes neither the current task nor its pause or approval state.
        require(update.keys() == {"pageReviews"} and type(update["pageReviews"]) is bool,
                "Save the preference for future page reviews separately.")
        state["pageReviews"] = update["pageReviews"]
        return
    phase = update.get("phase", state["phase"])
    require(type(phase) is int and 1 <= phase <= 7)
    field = {2: "decisions", 6: "connections"}.get(phase, "checks")
    allowed = {"phase", "paused", field}
    if phase in (1, 2):
        allowed.add("rules")
    if phase == 2:
        allowed.add("focus")
    if phase == 7:
        allowed.add("inventory")
    require(update.keys() <= allowed)
    state["phase"] = phase
    state["paused"] = update.get("paused", False)
    require(type(state["paused"]) is bool)

    rules, choices, links = state["rules"], state["decisions"], state["connections"]
    revisions = update.get("rules", {})
    changes = update.get(field, {})
    require(isinstance(revisions, dict) and isinstance(changes, dict))
    selected = {key: rules[key] for key in links}
    if phase == 7:
        if "inventory" in update:
            revisions = review_changes(state, update["inventory"])
        require("inventory" in state and changes.keys() <= state["checks"][7].keys(),
                "Compare the full inventory before checking changed items.")
    for key, version in revisions.items():
        require(alias(key) and alias(version))
        if version != rules.get(key):
            if key in rules:
                state["old_versions"].setdefault(key, []).append(rules[key])
            rules[key] = version
            if phase != 7 or choices.get(key) not in ("later", "skip"):
                choices[key] = "open"
            links.pop(key, None)
    for key, value in changes.items():
        require(alias(key))
        if field == "checks":
            require(type(value) is bool)
            state["checks"].setdefault(phase, {})[key] = value
        elif field == "decisions":
            require(key in rules and value in ("yes", "later", "skip", "open"))
            require(key not in state["inactive"] or value in ("skip", "later"),
                    "Confirm a replacement source before choosing a removed number.")
            choices[key] = value
            if value == "yes":
                links.setdefault(key, "waiting")
            else:
                links.pop(key, None)
        else:
            require(key in links and value in ("waiting", "blocked", "connected", "verified"))
            require(key not in state["inactive"] or value in ("waiting", "blocked"),
                    "Check the replacement source before reconnecting this number.")
            require(value != "verified" or links[key] in ("connected", "verified"),
                    "Check the dashboard connection before recording verification.")
            links[key] = value
    if "focus" in update:
        focus = update["focus"]
        require(alias(focus) and focus not in state["inactive"] and choices.get(focus) in ("open", "later"),
                "Choose an open question or one saved for later.")
        state["focus"] = focus
    elif phase != 2 or state.get("focus") in changes:
        state.pop("focus", None)
    if selected != {key: rules[key] for key in links}:
        # A different plan needs a fresh list of work, tests and release checks.
        for number in (3, 4, 5):
            state["checks"].pop(number, None)


def summary(state):
    phase = state["phase"]
    inactive = set(state["inactive"])
    choices = {k: v for k, v in state["decisions"].items() if k not in inactive}
    if phase == 2:
        tasks = {key: choice != "open" for key, choice in choices.items()}
    elif phase == 6:
        tasks = {key: status == "verified" for key, status in state["connections"].items()}
    else:
        tasks = state["checks"].get(phase, {})
    done, total = sum(tasks.values()), len(tasks)
    percent = 100 * done // total if total else None
    remaining = [key for key, complete in tasks.items() if not complete]
    labels = ("Discover", "Choose", "Make changes", "Check results", "Release",
              "Check dashboard connections", "Update my dashboard")
    task = labels[phase - 1]
    heading = task if phase in (1, 2, 7) else "Put it to work · " + task
    if total:
        verb = {2: "reviewed", 6: "verified", 7: "reviewed"}.get(phase, "complete")
        heading += f" · {percent}% {verb} ({done} of {total})"
    elif phase == 7:
        heading += " · No changes to review"
    else:
        heading += " · No items" if phase in (2, 6) else " · Still counting"
    breakdown = ""
    if phase == 2 and total:
        counts = Counter(choices.values())
        descriptions = {"yes": "chosen", "later": "saved for later", "skip": "skipped", "open": "left to review"}
        breakdown = " · ".join(f"{counts[key]} {text}" for key, text in descriptions.items() if counts[key])
        if done == total and counts["later"]:
            heading += f" · {counts['later']} saved for later"
    elif phase == 6 and remaining:
        blocked = [key for key in remaining if state["connections"][key] == "blocked"]
        if blocked:
            heading += f" · {len(blocked)} waiting for help"
            remaining.sort(key=lambda key: state["connections"][key] == "blocked")
    return dict(state, step={1: "Discover", 2: "Choose", 7: task}.get(phase, "Put it to work"),
                done=done, total=total, percent=percent, owner=heading, breakdown=breakdown,
                next=state.get("focus") or (remaining[0] if remaining else None),
                later=[key for key, choice in choices.items() if choice == "later"])


def private_folder(directory):
    folder = Path(directory).resolve()
    require(not any((p / ".git").exists() for p in (folder, *folder.parents)),
            "Use a private review directory outside Git.")
    return folder


def checkpoint(directory, scope, revision=None, update=None):
    """Replay the saved decisions. Publish each new entry atomically without overwriting."""
    require(alias(scope))
    folder = private_folder(directory)
    state = dict(phase=1, paused=False, rules={}, decisions={}, connections={}, checks={},
                 old_versions={}, inactive=[], scope=scope, pageReviews=False)
    files = sorted(folder.glob("progress-*.json"))
    for number, path in enumerate(files, 1):
        require(path.name == f"progress-{number:06d}.json" and not path.is_symlink(),
                "Check the saved sequence before continuing.")
        entry = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)
        require(isinstance(entry, dict) and entry.keys() == {"scope", "update"} and entry["scope"] == scope,
                "Check the review scope and directory.")
        apply(state, entry["update"])
    state["revision"] = len(files)
    if revision is None:
        require(files and update is None, "No saved review here. Check the directory.")
        return summary(state)

    require(type(revision) is int and revision == len(files), "Read the latest checkpoint first.")
    apply(state, update)
    state["revision"] += 1
    folder.mkdir(mode=0o700, parents=True, exist_ok=True)
    stream = tempfile.NamedTemporaryFile(dir=folder, mode="w", encoding="utf-8", delete=False)
    try:
        with stream:
            json.dump(dict(scope=scope, update=update), stream)
        target = folder / f"progress-{state['revision']:06d}.json"
        # Windows rename refuses collisions. On POSIX only a new link is safe here.
        if os.name == "nt":
            os.rename(stream.name, target)
        else:
            os.link(stream.name, target)
    finally:
        Path(stream.name).unlink(missing_ok=True)
    return summary(state)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory")
    parser.add_argument("scope")
    parser.add_argument("--save", type=int, metavar="REVISION", help="Apply a JSON update from stdin.")
    args = parser.parse_args()
    try:
        change = json.load(sys.stdin, object_pairs_hook=unique_keys) if args.save is not None else None
        print(json.dumps(checkpoint(args.directory, args.scope, args.save, change)))
    except (OSError, ValueError, RecursionError) as error:
        sys.exit(str(error) if type(error) is ValueError else
                 "Could not read or save progress. Check the private directory and revision.")
