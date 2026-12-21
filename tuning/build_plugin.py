"""Copy the skill and license into plugin/, the folder people install.

Anthropic's plugin directory doesn't accept the scripts in this repo, so the
plugin lives in its own folder with only the files it needs.

    python tuning/build_plugin.py           copy the files
    python tuning/build_plugin.py --check   only report whether the copies match
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
COPIES = {
    "skills/smart-voice/SKILL.md": "plugin/skills/smart-voice/SKILL.md",
    "LICENSE": "plugin/LICENSE",
}


def read(path):
    """Read text with the same line endings on every computer."""
    return path.read_text(encoding="utf-8").replace("\r\n", "\n") if path.exists() else None


def main():
    check_only = "--check" in sys.argv
    out_of_date = [new for old, new in COPIES.items() if read(ROOT / old) != read(ROOT / new)]
    if check_only:
        for name in out_of_date:
            print(f"out of date: {name}")
        print("Run python tuning/build_plugin.py" if out_of_date else "plugin/ matches the skill")
        return 1 if out_of_date else 0
    for old, new in COPIES.items():
        (ROOT / new).parent.mkdir(parents=True, exist_ok=True)
        (ROOT / new).write_text(read(ROOT / old), encoding="utf-8", newline="\n")
        print(f"copied {old} to {new}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
