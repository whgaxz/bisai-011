import os

ENTRY = (
    "I don't lose signal at night; I fake my own death at 2 a.m. "
    "because your 'one last ranked match' has lasted three years "
    "and I'm the only one here who can end it."
)


def main():
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
