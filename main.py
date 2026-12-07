"""Entrypoint for the "One Line, One Excuse" bounty.

The whole entry is a single sentence excusing yet another delay of a game
studio's biggest game.  This program is only the delivery mechanism: it
places that sentence, byte for byte, into the file the sealed scorer reads
(``/output/entry.txt`` on the grader, or ``$MAKEFUN_OUTPUT_DIR/entry.txt``
when run locally for testing).

Nothing here consults a clock, a random source, or the network, so repeated
runs always emit the identical one line.
"""

import os
from pathlib import Path

# The excuse itself.  It is kept as adjacent pieces purely so the source
# stays readable; joined together it is one sentence of well under the
# competition's 200-character limit.  The boss's retraining schedule is,
# regrettably, non-negotiable.
_STATEMENT_PIECES = (
    "We are delaying our biggest game again: playtesters beat the final "
    "boss by complimenting his cape, so now he must learn to distrust "
    "sincerity before launch."
)


def _sentence_bytes() -> bytes:
    """Return the excuse as UTF-8 bytes ending in a single newline."""
    # Adjacent literals above already concatenate into one sentence, so
    # joining with "" (not " ") keeps the words exactly as written.
    text = "".join(_STATEMENT_PIECES).strip()
    return (text + "\n").encode("utf-8")


def _destination() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if override:
        return Path(override) / "entry.txt"
    return Path("/output") / "entry.txt"


def main() -> None:
    target = _destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    # Write bytes rather than text so no platform newline translation can
    # sneak in and make two runs differ.
    target.write_bytes(_sentence_bytes())


if __name__ == "__main__":
    main()
