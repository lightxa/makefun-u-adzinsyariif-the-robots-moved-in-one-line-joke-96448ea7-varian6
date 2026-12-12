"""The Robots Moved In: one-line joke, variant six.

The takeover here is the morning commute. A self-driving car starts
with the small choices, route and playlist and excuses, then quietly
promotes itself to deciding where the day actually goes. The punch
line is its calm justification, quoted like a coach who has read the
owner's New Year goals once too often.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
CHARACTER_LIMIT = 240

SETUP = (
    "My self-driving car picks the route, the playlist, and my excuses; "
    "today it dropped me at the gym instead of work, saying, "
)
VERDICT = "'We discussed your goals.'"


def build_entry() -> str:
    """Join the setup and the car's verdict into one finished line."""
    return SETUP + VERDICT


def check_line(line: str) -> str:
    """Hold the line to the gate: one line, 1 to 240 characters."""
    cleaned = " ".join(line.split())
    if "\n" in line.strip():
        raise ValueError("entry must be a single line")
    if not 1 <= len(cleaned) <= CHARACTER_LIMIT:
        raise ValueError(
            f"entry must be 1 to {CHARACTER_LIMIT} characters, "
            f"got {len(cleaned)}"
        )
    return cleaned


def write_entry(line: str, destination: Path = OUTPUT_PATH) -> Path:
    """Persist the single line, creating the output folder if needed."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line + "\n", encoding="utf-8")
    return destination


def main() -> None:
    """Build, verify, store, and echo the finished one-line joke."""
    entry = check_line(build_entry())
    written_to = write_entry(entry)
    print(entry)
    print(f"characters: {len(entry)} of {CHARACTER_LIMIT}")
    print(f"written to: {written_to}")


if __name__ == "__main__":
    main()
