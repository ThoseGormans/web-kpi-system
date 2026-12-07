"""Build or verify the skill download from the Git index. Requires Python 3 and Git."""

import argparse
from io import BytesIO
from pathlib import Path
import subprocess
from zipfile import ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parents[1]
SKILL = "skills/web-kpi-system"
DOWNLOAD = ROOT / "downloads" / "web-kpi-system.zip"


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def package():
    for name in ("LICENSE", "CITATION.cff"):
        if git("show", f":{SKILL}/{name}") != git("show", f":{name}"):
            raise SystemExit(f"The staged copies of {name} differ.")
    staged = git("ls-files", "--stage", "-z", "--", SKILL).decode().split("\0")
    output = BytesIO()
    with ZipFile(output, "w") as archive:
        for entry in filter(None, staged):
            record, path = entry.split("\t", 1)
            mode, blob, stage = record.split()
            if mode not in ("100644", "100755") or stage != "0":
                raise SystemExit(f"Expected an ordinary staged file at {path}.")
            # Use Git bytes and fixed ZIP metadata on Windows, macOS, and Linux.
            info = ZipInfo(Path(path).relative_to("skills").as_posix())
            info.create_system = 3
            info.external_attr = int(mode, 8) << 16
            archive.writestr(info, git("cat-file", "blob", blob))
        if "web-kpi-system/SKILL.md" not in archive.namelist():
            raise SystemExit("The staged skill must include SKILL.md.")
    return output.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify the existing download.")
    args = parser.parse_args()
    data = package()
    if args.check:
        if not DOWNLOAD.is_file() or DOWNLOAD.read_bytes() != data:
            raise SystemExit("The download differs from the staged skill. Run this command without --check.")
        print("The download matches the staged skill.")
    else:
        DOWNLOAD.parent.mkdir(exist_ok=True)
        DOWNLOAD.write_bytes(data)
        print(f"Created {DOWNLOAD.name}.")


if __name__ == "__main__":
    main()
