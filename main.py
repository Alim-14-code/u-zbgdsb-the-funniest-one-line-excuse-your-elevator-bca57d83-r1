import os

# Winner pattern from similar one-line excuse finals: a named person, a
# specific year the grudge began, and the punchline saved for the last
# words. The elevator is not broken; it is collecting a debt.
ENTRY = (
    "I stopped between 11 and 12 because Mr. Voss on 12 still owes me "
    "a cable from 2016; until he pays, his tenants are my collateral."
)


def main():
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
