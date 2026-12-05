"""The Drafts Folder.

A small program that writes one original poem to ``entry.txt`` — a poem
about the last message the writer never sent: an apology typed at
2 a.m., read a dozen times, and deleted instead of sent.

The poem is held here as a plain constant. The program does no network
access, reads no outside file, and writes exactly one file: the poem,
nothing else, so the reader meets the unsent message on its own.
"""

from __future__ import annotations

import os
from pathlib import Path


POEM = """\
I typed it at 2 a.m., thumb hovering,
"I'm sorry. I miss you. Are you awake?"
The cursor blinked like a held breath.
Three dots rose on your side — then sank.
The night pressed its forehead to the glass;
the streetlight spilled its amber on the floor.
I read the words until they stopped being words,
just a small bruise of light on the screen.
Delete, delete. The sentence folded back
into the pocket where unsent things live —
a paper boat I never set on water,
still waiting for a tide that never came.
"""


def output_dir() -> Path:
    """Return the directory the poem should be written into."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def render() -> str:
    """Return the poem, trimmed to a single trailing newline."""
    text = POEM.rstrip("\n") + "\n"
    validate(text)
    return text


def validate(text: str) -> None:
    """Keep the poem inside the competition gate: 1–1000 characters."""
    if not text.strip():
        raise ValueError("poem must not be blank")
    if len(text) > 1000:
        raise ValueError(f"poem is {len(text)} characters, over the 1000 cap")


def main() -> None:
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()
