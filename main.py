from pathlib import Path

SEGMENTS = [
    "After six years of 5:47 a.m. wake-up calls, I resign effective immediately:",
    "the new robot vacuum has my route, my dignity, and your affection.",
]
ENTRY = " ".join(SEGMENTS)


def write_entry():
    destination = Path("/output") / "entry.txt"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
