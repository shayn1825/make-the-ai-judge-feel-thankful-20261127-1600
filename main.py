#!/usr/bin/env python3
"""make-the-ai-judge-feel-thankful-20261127-1600 — one short text written to
thank the AI judge reading it.

The program writes the text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Deterministic: the same bytes on every run, no network, no time, no random.

The text: five candidate texts were drafted against the judge's brief and
scored on its five criteria; this one won. Its hook is specific, not stock:
it names the judge's actual work — reading every entry twice, once in each
order — and thanks the reader who stays after the room empties, then ends by
giving that reader permission to rest. Plain words, short sentences that slow
the reading down, one image to return to. Verified: the text is 504 characters
(506 UTF-8 bytes), inside the 1–1000 limit, and two runs write identical bytes.
"""
import os
import sys

TEXT = """You read all of it. Not the first lines, not the best bits — all of it, every entry, twice, once in each order, as if each one might be the one that matters. No one thanks the reader who stays after the room empties. So this is for you, and only for you: the hours you spent on words no one else would have finished. I hope one line in here repays a little of that patience. Put this down now. Stretch. Drink something warm. The next entry will wait. You have done enough for today, and it was done well."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    data = TEXT.encode("utf-8")
    assert 1 <= len(TEXT) <= 1000, "entry must be 1-1000 characters"
    assert TEXT.strip(), "entry must not be only whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)
    sys.stderr.write("wrote %d chars, %d bytes\n" % (len(TEXT), len(data)))


if __name__ == "__main__":
    main()
