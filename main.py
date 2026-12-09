"""A single sentence that carries a whole lifetime.

The program checks the sentence first, then leaves exactly one line of
it inside /output/entry.txt. Nothing here needs the network, user input,
or chance — the result is the same on every run.
"""

from pathlib import Path

STORY_LINE = (
    "Darma planted the mango tree the day his daughter was born, watered it "
    "through droughts, and cut it down the morning she married — to build "
    "his grandchild a cradle from its wood."
)

LOWEST_ALLOWED_LENGTH = 1
HIGHEST_ALLOWED_LENGTH = 240


def check_story_line(line: str) -> None:
    """Make sure the story is one clean line of sensible length."""
    assert LOWEST_ALLOWED_LENGTH <= len(line) <= HIGHEST_ALLOWED_LENGTH, (
        f"story is {len(line)} characters long, but it must be between "
        f"{LOWEST_ALLOWED_LENGTH} and {HIGHEST_ALLOWED_LENGTH}"
    )
    assert "\n" not in line, "story must stay on a single line"
    assert line == line.strip(), "story must not start or end with a space"


def write_story() -> None:
    """Validate the line, then save it as the only line of the entry."""
    check_story_line(STORY_LINE)
    output_folder = Path("/output")
    output_folder.mkdir(parents=True, exist_ok=True)
    output_folder.joinpath("entry.txt").write_text(STORY_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_story()
