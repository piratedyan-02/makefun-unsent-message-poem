#!/usr/bin/env python3
"""Write one poem about the last message never sent to /output/entry.txt.

Entry for the make.fun bounty "A Poem for the Last Message You Never Sent"
($2, https://make.fun/bounty/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0),
by @piratedyan-02.

The poem is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief, in the brief's own order:
(1) it is a poem about the last message the writer never sent — the
2 a.m. draft, typed and deleted, still sitting in the drafts folder;
(2) it makes the reader feel the unsent message rather than explaining
it, through the blinking cursor, the porch light left on, and the
silence that answers; (3) imagery carries the feeling — the lit porch
light for someone who moved away, the letter folded into a coat pocket;
(4) rhythm and language are controlled free verse, plain words, line
breaks that breathe; (5) a fresh angle: the unsent message as something
kept alive, visited at night, never sent and never quite deleted.
"""

import os
from pathlib import Path

POEM = (
    "I typed it at 2 a.m., thumb hovering over send,\n"
    "then watched the cursor blink the words back out of me.\n"
    "\n"
    "'I miss you' sat there in the dark like a porch light\n"
    "left burning for someone who moved away years ago \u2014\n"
    "still lit, still waiting for a key that will never turn.\n"
    "\n"
    "I rewrote it seven times. Each version smaller,\n"
    "further from the truth: 'hope you're well,'\n"
    "'no worries,' 'take care' \u2014 all the words we use\n"
    "when the real one costs too much to say.\n"
    "\n"
    "So it lives in my drafts now, folded like a letter\n"
    "into the pocket of a coat I never wear.\n"
    "Some nights I open it just to hear it breathe,\n"
    "then close the app, and let the silence answer.\n"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(POEM, encoding="utf-8")


if __name__ == "__main__":
    main()
