#!/usr/bin/env python3
"""Checks the rules in AGENTS.md that can be checked. No dependencies."""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME = "agent-ready-repo"
SKILL = ROOT / "skills" / NAME
MAX_WORDS = 1600
MAX_DESCRIPTION = 1024

errors: list[str] = []


def error(message: str) -> None:
    errors.append(message)


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def front_matter(text: str) -> dict[str, str]:
    block = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not block:
        error("SKILL.md must start with a YAML header between two '---' lines.")
        return {}
    fields = {}
    for line in block.group(1).splitlines():
        key, sep, value = line.partition(":")
        if sep:
            fields[key.strip()] = value.strip()
    return fields


def numbered_items(text: str, heading: str) -> int:
    section = re.search(rf"^## {re.escape(heading)}\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    if not section:
        error(f"Section '{heading}' not found.")
        return -1
    return len(re.findall(r"^\d+\. ", section.group(1), re.M))


def check_skill() -> None:
    text = read(SKILL / "SKILL.md")
    fields = front_matter(text)
    if fields.get("name") != NAME:
        error(f"SKILL.md: the name field must be '{NAME}', like its folder.")
    description = fields.get("description", "")
    if not description:
        error("SKILL.md: the description is empty.")
    elif len(description) > MAX_DESCRIPTION:
        error(f"SKILL.md: the description is {len(description)} characters, {MAX_DESCRIPTION} at most.")
    words = len(text.split())
    if words > MAX_WORDS:
        error(f"SKILL.md is {words} words, {MAX_WORDS} at most: move the detail to references/.")

    skill_principles = numbered_items(text, "The principles of the method")
    readme_principles = numbered_items(read(ROOT / "README.md"), "The method in brief")
    if skill_principles >= 0 and readme_principles >= 0 and skill_principles != readme_principles:
        error(f"SKILL.md lists {skill_principles} principles, the README {readme_principles}: align them.")


def check_reserved_names() -> None:
    for path in SKILL.rglob("*"):
        if path.name in {"AGENTS.md", "CLAUDE.md"}:
            error(
                f"{path.relative_to(ROOT)}: a file in the skill must not be named {path.name}; "
                "the tool would load it as instructions once the skill is installed."
            )


def check_links() -> None:
    files = [ROOT / "README.md", ROOT / "AGENTS.md", ROOT / "CHANGELOG.md"]
    files += [f for f in SKILL.rglob("*.md") if "assets" not in f.parts]
    for file in files:
        if not file.exists():
            continue
        for target in re.findall(r"\]\(([^)\s]+)\)", read(file)):
            if re.match(r"^[a-z]+:", target) or target.startswith("#"):
                continue
            path = (file.parent / target.split("#")[0]).resolve()
            if not path.exists():
                error(f"{file.relative_to(ROOT)}: the link '{target}' leads to no file.")


def check_package() -> None:
    plugin = json.loads(read(ROOT / ".claude-plugin" / "plugin.json"))
    marketplace = json.loads(read(ROOT / ".claude-plugin" / "marketplace.json"))
    if plugin.get("name") != NAME:
        error(f"plugin.json: name must be '{NAME}'.")
    names = [p.get("name") for p in marketplace.get("plugins", [])]
    if NAME not in names:
        error(f"marketplace.json: no plugin entry is named '{NAME}'.")

    heading = re.search(r"^## (\d+\.\d+\.\d+)", read(ROOT / "CHANGELOG.md"), re.M)
    if not heading:
        error("CHANGELOG.md: no version heading '## X.Y.Z' found.")
    elif heading.group(1) != plugin.get("version"):
        error(
            f"Version: plugin.json says {plugin.get('version')}, "
            f"the first heading of CHANGELOG.md says {heading.group(1)}."
        )


def main() -> int:
    check_skill()
    check_reserved_names()
    check_links()
    check_package()
    if errors:
        print(f"{len(errors)} problem(s):")
        for message in errors:
            print(f"- {message}")
        return 1
    print("All checks pass.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
