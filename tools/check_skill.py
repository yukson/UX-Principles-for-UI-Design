#!/usr/bin/env python3
"""Check citations and file references in the skill."""
import re
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent / "skills" / "ux-principles-for-ui-design"
KEY = re.compile(r"\[([A-Z]\w{2,})\](?!\()")


def main():
    errors = []
    sources = (SKILL / "references" / "sources.md").read_text(encoding="utf-8")
    keys = [k for k in re.findall(r"^\| (\w+) \|", sources, re.M) if k != "Key"]
    for key in sorted({k for k in keys if keys.count(k) > 1}):
        errors.append(f"sources.md: duplicate key {key}")

    cited = set()
    for path in sorted(SKILL.rglob("*.md")):
        if path.name == "sources.md":
            continue
        found = set(KEY.findall(path.read_text(encoding="utf-8")))
        cited |= found
        for key in sorted(found - set(keys)):
            errors.append(f"{path.name}: unknown source {key}")
    for key in sorted(set(keys) - cited):
        errors.append(f"sources.md: {key} is never cited")

    skill = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    for name in sorted(set(re.findall(r"`((?:references|scripts)/[^`\s]+)`", skill))):
        if not (SKILL / name).is_file():
            errors.append(f"SKILL.md: missing file {name}")

    if errors:
        print("\n".join(errors))
        return 1
    print(f"OK: {len(keys)} sources, all citations and files found")
    return 0


if __name__ == "__main__":
    sys.exit(main())
