#!/usr/bin/env python3
"""Print the ordered rules in rules.md as a Mihomo configuration snippet."""
import argparse
import re
from pathlib import Path


DOCUMENT = Path(__file__).with_name("rules.md")


def read_block(document: str, name: str) -> list[str]:
    marker = f"<!-- mihomo:{name} -->\n```yaml\nrules:\n"
    if document.count(marker) != 1:
        raise ValueError(f"Expected one {name} rules block")
    body, end, _ = document.split(marker, 1)[1].partition("\n```")
    lines = body.splitlines()
    if not end or not lines or (name != "base" and any(
        not line.startswith("  - ") or not line[4:] for line in lines
    )):
        raise ValueError(f"Invalid {name} rules block")
    return lines



def read_base_rules(document: str) -> list[str]:
    lines = read_block(document, "base")
    active = []
    seen = set()
    previous = None
    for number, line in enumerate(lines, 1):
        item = re.fullmatch(r"  (-|# -) ([^#]+) # halo:([1-9][0-9]*):(0|-?[1-9][0-9]*)", line)
        if not item or item[2] != item[2].strip():
            raise ValueError(f"Invalid base rule metadata on line {number}")
        rule_id, rank = int(item[3]), int(item[4])
        key = (rank, rule_id)
        if (rule_id >= 2**31 - 1 or not -(2**31) <= rank < 2**31
                or rule_id in seen or (previous is not None and key <= previous)):
            raise ValueError(f"Invalid ID or sort order on base rule line {number}")
        if item[2].startswith("MATCH,") and (item[1] != "-" or number != len(lines)):
            raise ValueError("Keep the MATCH rule enabled at the end")
        seen.add(rule_id)
        previous = key
        if item[1] == "-":
            active.append(f"  - {item[2]}")
    return active


def render(document: str, playstation: bool = False) -> str:
    base = read_base_rules(document)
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
