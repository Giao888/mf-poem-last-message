# Strategy — The Drafts Folder

## The poem's angle

Most unsent-message poems state the feeling ("I miss you, I'm sorry").
This one stages the *moment* instead: a thumb hovering at 2 a.m., the
cursor blinking, three dots rising and sinking. The reader feels the
message through the small physical details of almost sending it, never
through an explanation of what it says.

## Craft choices

- **One scene, one night.** Everything happens in a single room at
  2 a.m., so the images (glass, streetlight amber, screen light) share
  one cold light and reinforce each other.
- **The deleted message as an object.** "Delete, delete" turns the act
  into a sound; the folded-back sentence and the paper boat give the
  unsent words a body that can wait, sink, or never arrive.
- **Restraint in the ending.** The last line does not resolve the
  apology or the missing. An unsent message has no ending, so the poem
  ends on waiting — the feeling the judge is asked to weigh first.
- **Tight length.** Twelve lines, about 500 characters: long enough to
  build the scene, short enough that every line carries weight.

## Program

`main.py` holds the poem as a constant and writes it, unchanged, to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`). It validates the
text against the 1–1000 character gate before writing, uses no network,
reads no outside file, and writes no other file.
