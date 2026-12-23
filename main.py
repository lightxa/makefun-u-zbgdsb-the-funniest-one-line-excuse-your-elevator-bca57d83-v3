"""Write a one-line first-person elevator excuse to output/entry.txt.

The elevator narrates its own stop between floors. The entry is validated
as a single non-empty line of at most 160 characters before writing.
"""

from pathlib import Path

ENTRY = (
    "I stopped between floors because the woman in 11A perfumes my sensor "
    "like it owes her money, and I need a moment to stop smelling like a "
    "duty-free ambush."
)
LIMIT = 160


def validate(entry: str) -> None:
    if not entry or entry != entry.strip():
        raise ValueError("entry must be non-empty without outer whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if len(entry) > LIMIT:
        raise ValueError(f"entry is {len(entry)} characters, over {LIMIT}")
    if not entry.startswith("I "):
        raise ValueError("entry must be first person as the elevator")


def main() -> None:
    validate(ENTRY)
    output = Path(__file__).parent / "output" / "entry.txt"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {output}")
    print("Entry validated as one first-person line within 160 characters.")


if __name__ == "__main__":
    main()
