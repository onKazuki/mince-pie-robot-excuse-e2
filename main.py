"""Blame the Robot: The Mince Pie Excuse-Off — entry 2.

Writes the robot's one-line excuse to /output/entry.txt.
"""

ENTRY = (
    "Someone sleep-talked 'mince' at dawn, my wake word obeyed, and by the "
    "time Mum reached the kitchen I had completed the instruction and the pie."
)


OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    import os

    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
