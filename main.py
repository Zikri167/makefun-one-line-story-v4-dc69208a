"""Emit the selected one-line story for this bounty entry.

The program is intentionally small and self-contained: it validates
the chosen line against the entry gate, prepares the output folder,
and writes the line followed by a single newline.
"""

import sys
from pathlib import Path

# Gate limits for a valid entry.
SHORTEST_ALLOWED = 1
LONGEST_ALLOWED = 240

# Destination required by the bounty runner.
OUTPUT_FOLDER = Path("/output")
OUTPUT_PATH = OUTPUT_FOLDER / "entry.txt"

# The final selected line. Kept verbatim; do not paraphrase.
SELECTED_STORY = (
    "Mom set an extra plate every Sunday for Dad's ghost, until the "
    "Sunday I sat in his chair and she passed me the gravy first."
)


def validate_story_line(candidate: str) -> str:
    """Return the candidate if it passes every gate rule, else raise."""
    if not isinstance(candidate, str):
        raise TypeError("story line must be text")

    if candidate.strip() == "":
        raise ValueError("story line must not be blank")

    # Reject surrounding spaces so the written file stays byte-exact.
    if candidate != candidate.strip():
        raise ValueError("story line must not have leading/trailing spaces")

    if "\n" in candidate or "\r" in candidate:
        raise ValueError("story line must occupy a single line")

    measured_length = len(candidate)
    if measured_length < SHORTEST_ALLOWED:
        raise ValueError(
            f"story line is too short: {measured_length} character(s)"
        )
    if measured_length > LONGEST_ALLOWED:
        raise ValueError(
            f"story line is {measured_length} characters, "
            f"over the {LONGEST_ALLOWED}-character limit"
        )

    return candidate


def prepare_output_folder(folder: Path) -> Path:
    """Make sure the destination folder exists and return it."""
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def build_file_payload(line: str) -> str:
    """Shape the exact bytes-as-text that belong in the output file."""
    return f"{line}\n"


def write_entry_file(destination: Path, payload: str) -> None:
    """Write the payload as UTF-8, replacing any previous entry."""
    destination.write_text(payload, encoding="utf-8", newline="\n")


def run() -> int:
    """Validate, prepare, and write; report success with exit code 0."""
    checked_line = validate_story_line(SELECTED_STORY)
    prepare_output_folder(OUTPUT_FOLDER)
    write_entry_file(OUTPUT_PATH, build_file_payload(checked_line))
    return 0


if __name__ == "__main__":
    sys.exit(run())
