"""Entry program for make.fun bounty: Bitcoin Next Friday: One Number, One Reason.

Writes the entry text to /output/entry.txt (the text the judge reads).
Run: python3 main.py
"""
from pathlib import Path

ENTRY = "Bitcoin $45,250 on Friday Dec 18: last week's ETF inflow was one fund for three days, then -$238M left after the Fed's Dec 9 hike."


def main():
    out = Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path("output")
        out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
