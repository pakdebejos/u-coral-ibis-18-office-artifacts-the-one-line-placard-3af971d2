"""Microwave C 2011 Enamelled Steel: one-line entry for make.fun.

The program writes exactly one line - the drafted winning line for the 'Office Artifacts: The One-Line Placard Contest' bounty - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 157 UTF-8 characters, inside the 1-180 gate.
"""
import os

LINE = 'Microwave, c. 2011. Enamelled steel, faint smell of fish. A communal hearth where lunch was warmed and resentments were kept hot. Bequest of the night shift.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
