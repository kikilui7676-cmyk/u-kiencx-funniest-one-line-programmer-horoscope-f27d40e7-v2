"""One-line programmer horoscope: write the entry to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os

LINE = "Saturn says this week you will finally delete the dead code \u2014 and learn it was the only thing holding the login page up."

# The sealed gate accepts UTF-8 text of 1 to 159 characters, not only whitespace.
if not 1 <= len(LINE) <= 159:
    raise SystemExit("entry line must be 1-159 characters, got %d" % len(LINE))


def write_entry(line, out_dir):
    """Write exactly one line, no trailing newline, so the file holds the line only."""
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    write_entry(LINE, out_dir)


if __name__ == "__main__":
    main()
