#!/usr/bin/env python3
"""Print the ordered rules in rules.md as a Mihomo configuration snippet."""
import argparse
from pathlib import Path


DOCUMENT = Path(__file__).with_name("rules.md")


def read_block(document: str, name: str) -> list[str]:
    marker = f"<!-- mihomo:{name} -->\n```yaml\nrules:\n"
    if document.count(marker) != 1:
        raise ValueError(f"Expected one {name} rules block")
    body, end, _ = document.split(marker, 1)[1].partition("\n```")
    lines = body.splitlines()
    if not end or not lines or any(not line.startswith("  - ") or not line[4:] for line in lines):
        raise ValueError(f"Invalid {name} rules block")
    return lines


def render(document: str, playstation: bool = False) -> str:
    base = read_block(document, "base")
    prefix = read_block(document, "playstation")
    if [i for i, line in enumerate(base) if line.startswith("  - MATCH,")] != [len(base) - 1]:
        raise ValueError("Keep exactly one MATCH rule at the end of the base rules")
    if any(line.startswith("  - MATCH,") for line in prefix):
        raise ValueError("Do not use MATCH in the PlayStation prefix")
    return "rules:\n" + "\n".join((prefix if playstation else []) + base) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--playstation", action="store_true", help="Prepend the optional PlayStation rules")
    args = parser.parse_args()
    try:
        print(render(DOCUMENT.read_text(encoding="utf-8"), args.playstation), end="")
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
