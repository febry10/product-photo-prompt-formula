#!/usr/bin/env python3
"""The Product Photo Prompt Formula.

Writes one reusable fill-in prompt formula plus one filled example that
turns any small product into a studio-quality e-commerce photo.

The entry text is a fixed, deterministic string: a one-sentence template
whose every photographic decision is a bracketed slot, followed by one
filled example on a specific small product. The whole entry stays under
120 words and within the 780-character gate.
"""

import os
import sys

# The entry: template + filled example, exactly as judged.
ENTRY = (
    "TEMPLATE: Studio product photo of [PRODUCT], [COLOUR] [MATERIAL], "
    "centred on [SURFACE] against [BACKGROUND], lit by [LIGHTING], shot "
    "[CAMERA ANGLE] with [LENS], [STYLE], sharp focus, true-to-life "
    "colours, no text, no hands, no extra props.\n"
    "EXAMPLE: Studio product photo of a matte black ceramic pour-over "
    "coffee dripper, centred on a pale oak board against a warm cream "
    "seamless backdrop, lit by soft window light from the left with a "
    "gentle shadow to the right, shot at a three-quarter angle slightly "
    "above eye level with an 85mm lens, clean minimal e-commerce style, "
    "sharp focus, true-to-life colours, no text, no hands, no extra props."
)


def main() -> int:
    # The grader provides /output; create it if a local run has none.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    # Gate sanity: 1-780 characters, under 120 words.
    if not 1 <= len(ENTRY) <= 780:
        print(f"entry is {len(ENTRY)} characters; gate needs 1-780", file=sys.stderr)
        return 1
    if len(ENTRY.split()) >= 120:
        print(f"entry is {len(ENTRY.split())} words; brief needs under 120", file=sys.stderr)
        return 1

    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
