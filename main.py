"""The Hundred-Play Pitch Jam entry.

Writes a four-line game pitch to /output/entry.txt: name, hook,
core loop, and why it replays. Standard library only, deterministic.
"""

import os

PITCH_LINES = (
    "Name: Lowtide Post",
    "Hook: You are a paper-boat postman racing a harbor that empties "
    "and floods, so the same street is a shortcut one minute and a "
    "drowning trap the next.",
    "Core loop: In the first 30 seconds you plot a route between "
    "rooftops, ride the falling tide through alleys, toss letters "
    "to lit windows, and grab stamps before the water returns.",
    "Why replay: Tide height, wind, recipients, and which alleys "
    "open change every run; new stamps bend your route, and a "
    "perfect no-soak delivery unlocks storm routes worth "
    "chasing once more.",
)


def build_entry() -> str:
    """Join the four pitch lines and enforce the entry limits."""
    text = "\n".join(PITCH_LINES)
    if len(PITCH_LINES) != 4:
        raise ValueError("the pitch must have exactly four lines")
    if not 1 <= len(text) <= 800:
        raise ValueError(f"entry must be 1-800 characters, got {len(text)}")
    if len(text.split()) > 120:
        raise ValueError("entry must stay within 120 words")
    return text


def write_entry(text: str) -> str:
    """Write the pitch to /output/entry.txt and return its path."""
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    return path


def main() -> None:
    write_entry(build_entry())


if __name__ == "__main__":
    main()
