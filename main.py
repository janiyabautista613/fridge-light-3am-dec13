"""Your Fridge Light Saw Everything at 3 A.M.

Writes one line (1-160 characters) spoken by the fridge light to
``entry.txt`` in the output directory. The line names a concrete
leftover, the excuse mumbled mid-bite, who gets blamed at breakfast,
and turns on its final clause.
"""

import os

LINE = (
    "3 a.m. I've watched you eat your sister's cold lasagna with your "
    "hands, mumbling 'just evening it out.' At breakfast blame Dad "
    "again — he moved out in March."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    assert 1 <= len(LINE) <= 160, len(LINE)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
