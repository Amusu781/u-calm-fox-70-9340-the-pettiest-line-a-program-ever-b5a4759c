"""Write the pettiest line a program ever delivered to /output/entry.txt.

The gate allows exactly one line of 1 to 140 characters, so the line is
written verbatim with no trailing newline.
"""

import os

LINE = "The update waited until 2:59 a.m., restarted my laptop mid-sentence, and reopened all 47 tabs — including the one I'd closed twice."

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def clear_output_contents():
    """Remove the contents of /output, never the directory itself."""
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)


def main():
    # Guard the gate before writing: one line, at most 140 characters.
    assert "\n" not in LINE and len(LINE) <= 140, "entry line breaks the gate"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    clear_output_contents()
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
