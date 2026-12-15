import os

PRICE = "$45,600"
DAY = "Friday Dec 18"
REASON_PARTS = [
    "the $646M liquidation flush held $43,600 support, ",
    "but DXY near 106 caps the bounce below $46k.",
]


def build_entry():
    reason = "".join(REASON_PARTS)
    entry = f"Bitcoin {PRICE} on {DAY}: {reason}\n"
    # Gate guard: one number, one reason, at most 160 characters.
    assert len(entry) <= 160, len(entry)
    return entry


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(build_entry())


main()
