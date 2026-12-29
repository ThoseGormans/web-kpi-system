"""Find changed source files and update a private, fictional dashboard from reviewed proposals."""

import argparse
import hashlib
import json
import os
import stat
import sys
from pathlib import Path

import build_dashboard as dashboard
from progress import alias, checkpoint, private_folder, require


SOURCE_TYPES = set(".html .htm .js .jsx .mjs .cjs .ts .tsx .vue .svelte .astro .php .py .rb "
                   ".go .java .kt .cs .cshtml .razor .swift .dart .rs .sql .graphql".split())
SKIP = {"node_modules", "vendor", "dist", "build", "coverage", "__pycache__", "venv", "target"}


def scan(root, previous=None):
    """Fingerprint code in one authorized tree. File changes are leads, never proof of KPIs."""
    root = Path(root).resolve(strict=True)
    require(root.is_dir(), "Choose a source folder.")
    identity = hashlib.sha256(os.fsencode(root)).hexdigest()
    before = {}
    if previous is not None:
        require(previous.get("root") == identity and isinstance(previous.get("files"), dict),
                "Use a snapshot of this same source folder.")
        before = previous["files"]
    files = {}
    pending = [root]
    while pending:
        for path in pending.pop().iterdir():
            if path.name.startswith(".") or path.name.lower() in SKIP:
                continue
            info = path.lstat()
            if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT:
                continue
            if stat.S_ISDIR(info.st_mode):
                pending.append(path)
            elif stat.S_ISREG(info.st_mode) and path.suffix.lower() in SOURCE_TYPES:
                digest = hashlib.sha256()
                with path.open("rb") as stream:
                    for block in iter(lambda: stream.read(65536), b""):
                        digest.update(block)
                files[path.relative_to(root).as_posix()] = digest.hexdigest()
    changes = {"added" if previous is not None else "baseline": sorted(files.keys() - before.keys()),
               "changed": sorted(key for key in files.keys() & before.keys() if files[key] != before[key]),
               "removed": sorted(before.keys() - files.keys())}
    return {"root": identity, "files": files}, changes


def update_sample(state, data, plan):
    """Use the reviewed scope and current decisions, never approvals from a returned file."""
    dashboard.validate(data)
    dashboard.fields(plan, dashboard.SOURCE_CONTEXT + ("reviewScope",), ("revision", "permitted", "suggestions"))
    require(plan["reviewScope"] == state["scope"], "Use the plan for this review.")
    require(data["fictional"] and all(plan[k] == data[k] for k in dashboard.SOURCE_CONTEXT),
            "Use a fictional copy for the same audience, scope and dates.")
    require(type(plan["revision"]) is int and plan["revision"] == state["revision"]
            and state["phase"] == 7 and not state["paused"] and state["next"] is None,
            "Finish the current review and check the latest revision first.")
    allowed, candidates = plan["permitted"], plan["suggestions"]
    require(isinstance(allowed, dict) and isinstance(candidates, list)
            and all(alias(k) and alias(v) for k, v in allowed.items()),
            "Check the permitted list and suggestions.")
    active = {key: version for entry in state["inventory"].values()
              for key, version in entry["rules"].items()}
    eligible = {k for k, v in allowed.items() if v == active.get(k) == state["rules"].get(k)
                and state["decisions"][k] == "open"}
    keep, review, include = [], [], []
    for item in data["items"]:
        key, version = item["id"], item["version"]
        decision = state["decisions"].get(key)
        permitted = allowed.get(key) == version and decision not in ("later", "skip")
        current = active.get(key) == version == state["rules"].get(key)
        if item.get("suggested"):
            if not permitted or not current:
                continue
        else:
            require(permitted, "Check access and choices for placed or hidden cards before exporting.")
            if not current:
                review.append(key)
        saved = item.copy()
        if decision != "yes" or not current:
            saved["approval"] = "Pending"
        else:
            saved.pop("newSuggestion", None)
        keep.append(saved)
    seen = set()
    for item in candidates:
        dashboard.fields(item, dashboard.SUGGESTION_TEXT, (), ("period", "value", "check"))
        key = item["id"]
        require(key not in seen, "Use one proposal per KPI.")
        seen.add(key)
        if key in eligible and item["version"] == allowed[key]:
            require(item.get("period", data["period"]) == data["period"], "Check the sample period.")
            include.append(item)
    updated = dashboard.merge_suggestions(dict(data, items=keep), include)
    return updated, review


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="task", required=True)
    inspect = commands.add_parser("scan", help="Compare code with a previous private snapshot.")
    inspect.add_argument("root", type=Path)
    inspect.add_argument("output", type=Path)
    inspect.add_argument("--previous", type=Path)
    sample = commands.add_parser("sample", help="Make an updated copy with optional KPIs.")
    sample.add_argument("directory", type=Path)
    sample.add_argument("scope")
    sample.add_argument("dashboard", type=Path)
    sample.add_argument("plan", type=Path)
    sample.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        private_folder(args.output.parent)
        if args.task == "scan":
            require(args.output.suffix.lower() == ".json", "Save a new private JSON snapshot.")
            prior = dashboard.read_json(args.previous) if args.previous else None
            snapshot, report = scan(args.root, prior)
            content = json.dumps(snapshot, sort_keys=True).encode("ascii")
        else:
            require(args.output.suffix.lower() == ".html", "Choose a new HTML file.")
            state = checkpoint(args.directory, args.scope)
            data = dashboard.read_dashboard(args.dashboard)
            updated, review = update_sample(state, data, dashboard.read_json(args.plan))
            content = dashboard.render(updated, dashboard.TEMPLATE.read_bytes())
            ids = {(item["id"], item["version"]) for item in data["items"]}
            report = {"added": [item["id"] for item in updated["items"] if (item["id"], item["version"]) not in ids],
                      "reviewPlaced": review}
        dashboard.write_outputs([(args.output, content)])
        print(json.dumps(report))
    except FileExistsError:
        sys.exit("Choose a new output file. The earlier copy is unchanged.")
    except (OSError, ValueError, RecursionError) as error:
        sys.exit(str(error) if type(error) in (ValueError, dashboard.Invalid) else
                 "Check the files, format and access. Do not treat this review as complete.")


if __name__ == "__main__":
    main()
