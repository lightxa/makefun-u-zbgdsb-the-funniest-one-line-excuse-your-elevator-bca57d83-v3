"""Write the one-line elevator excuse to output/entry.txt."""
from pathlib import Path

LINE = (
    "I stopped between floors because the woman in 11A perfumes my sensor "
    "like it owes her money, and I need a moment to stop smelling like a "
    "duty-free ambush."
)


def main() -> None:
    assert LINE.strip() == LINE and LINE, "entry must be non-empty"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert len(LINE) <= 160, f"entry is {len(LINE)} chars, limit is 160"
    output = Path(__file__).resolve().parent / "output" / "entry.txt"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")
    print(f"{LINE} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
