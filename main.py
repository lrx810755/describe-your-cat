"""Entry for make.fun: Describe Your Cat in One Line."""
import os

# The entry line: 164 characters, limit 200.
# Written by this program to $MAKEFUN_OUTPUT_DIR/entry.txt, no trailing newline.
LINE = (
    "Orange tabby, one ear permanently folded from a fight with the curtains, "
    "who sleeps on my laptop keyboard at 3 a.m. "
    "like a heated throne he thinks he pays rent for."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
