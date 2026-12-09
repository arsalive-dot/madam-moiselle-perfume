#!/usr/bin/env python3
"""Write one short DIY recipe for an inspired-by Madam Moiselle perfume.

The recipe recreates the scent from its public notes (top: orange,
mandarin, bergamot, orange blossom; heart: Turkish rose, jasmine,
ylang ylang, mimosa; base: patchouli, white musk, vanilla, vetiver,
tonka, opoponax) with proportions, maceration steps and safety notes.
"""

import os
import stat
import tempfile

ENTRY = (
    "Madam Moiselle: 20ml alcohol. "
    "Top 4 orange, 3 mandarin, 3 bergamot, 2 orange blossom; "
    "heart 3 Turkish rose, 2 jasmine, 2 ylang ylang, 1 mimosa; "
    "base 2 patchouli, 2 white musk, 2 vanilla, 1 vetiver, 1 tonka, 1 opoponax. "
    "Macerate 4 wks, shake. "
    "Patch-test; flammable, off eyes."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir="/output", prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            handle.write(ENTRY)
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, "/output/entry.txt")
        os.chmod("/output/entry.txt", 0o644)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
