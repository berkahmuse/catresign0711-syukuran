#!/usr/bin/env python3
"""Write one formal resignation line from a house cat poached by the neighbors.

The register stays perfectly corporate; only the compensation package
(premium tuna, a spotless litter box, an undisturbed sunbeam) betrays
that the departing employee is, in fact, a cat.
"""

import os

CLAUSES = (
    "I hereby resign effective immediately:",
    "the neighbors have headhunted me with premium tuna,",
    "a spotless litter box,",
    "and a sunbeam no vacuum has disturbed.",
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    line = " ".join(CLAUSES)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
