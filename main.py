import os

# One percent, one long goodbye, then the Irish exit.
# The phone and its owner share the same party manners.
TEXT = (
    "My phone dies at 1% the way I leave parties: announces it "
    "for an hour, then vanishes mid-sentence."
)


def main():
    assert 1 <= len(TEXT) <= 140, "joke line must fit the gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
