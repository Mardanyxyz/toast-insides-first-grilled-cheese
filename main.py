"""Write the one-line grilled cheese recipe to the harness output file.

The trick is toasting the insides first: a dry, crisp inner face keeps
the crumb from going soggy under the cheese, so the sandwich stays
crisp inside and out while the grated blend melts low and slow.
"""

import os

LINE = (
    "Toast insides of two 1/2-inch sourdough slices 30 seconds in a "
    "dry pan, spread 1 tsp butter on each outside, fill with 30g "
    "each grated Gruyere and Cheddar, cook on low 3 min per side "
    "until deep gold."
)


def main() -> None:
    """Write the single sentence, checking the gate limits first."""
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line is {len(LINE)} characters, gate is 1-200")
    if "\n" in LINE or not LINE.endswith("."):
        raise ValueError("line must be one clean sentence")
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
