import os

ENTRY = "Well-done steak is the only honest way to eat beef \u2014 anything rarer is just a cow that died for your performance art."


def main():
    # Gate self-check: one sentence, one line, 1-180 chars.
    assert 1 <= len(ENTRY) <= 180, "entry length out of gate"
    assert "\n" not in ENTRY and ENTRY == ENTRY.strip(), "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
