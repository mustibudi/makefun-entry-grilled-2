"""Entry program: writes the one-line recipe to /output/entry.txt.

The recipe is kept as one constant so the printed line stays stable
between runs; only the writing step touches the filesystem.
"""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

# Sourdough, two cheeses, parmesan crust, low heat under a lid.
ENTRY = (
    "Mayo two sourdough slices, sandwich 60g grated aged cheddar and 40g "
    "mozzarella over Dijon, dust outsides with parmesan, griddle low under "
    "a lid 4 minutes a side, rest 1 minute, cut diagonally."
)


def write_entry(path: Path = OUTPUT) -> None:
    """Write the recipe, creating the output folder when needed."""
    if "\n" in ENTRY or not ENTRY.endswith("."):
        raise ValueError("recipe must stay on one line and end cleanly")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
