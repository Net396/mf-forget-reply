"""Entry: the funniest excuse for forgetting to reply.

One standalone sentence of at most 200 characters,
written to entry.txt. The reply was composed in the
shower, where all great replies go to die.
"""
import os

TEXT = (
    "I did reply: in the shower, out loud, perfect "
    "wording, great timing. My phone never got the memo."
)


def check_line(line):
    # Excuse first, phone blamed last.
    assert "in the shower" in line
    assert line.endswith("never got the memo.")
    return line


def main():
    check_line(TEXT)
    assert "\n" not in TEXT and len(TEXT) <= 200, len(TEXT)
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
