"""Entry for make.fun: One-Star Review of Something Essential.

A deadpan one-star complaint against sleep, filed in earnest, with the
twist saved for the last few words.
"""
import os

LINE = "1 star for sleep: promises eight hours, delivers six, and the two it steals are always the ones before the big day."
MAX_CHARS = 160


def write_entry(out_dir):
    assert LINE.strip() and "\n" not in LINE and len(LINE) <= MAX_CHARS
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


def main():
    write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))


if __name__ == "__main__":
    main()
