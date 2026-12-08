"""Christmas Day Bitcoin Call — make.fun entry.

Writes a short English Bitcoin outlook ending with a Christmas Day 2026
price call to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
The gate requires UTF-8 text of 1-800 characters, not only whitespace.
"""

import os

ENTRY = (
    "Bitcoin trades near $47,500 on 8 Dec, up 17% from its $40,833 low on "
    "5 Dec \u2014 a 3-year low \u2014 after a 62% fall from its "
    "$126,080 October 2025 high. The rebound follows forced long "
    "liquidations, not fresh buying \u2014 not yet a turn.\n"
    "\n"
    "The drivers that matter: US spot ETFs lost $1.8bn in the week to "
    "4 Dec, the second-largest weekly outflow ever, with BlackRock's IBIT "
    "down $1.54bn \u2014 six straight weeks totalling $7.8bn. "
    "Quantum-security fears triggered the panic, and $3bn of positions "
    "were liquidated on 3 Dec. The Fed decides rates on 10 Dec; a dovish "
    "signal is the one catalyst that could flip ETF flows.\n"
    "\n"
    "Call: $50,000 on Christmas Day, range $43,000\u2013$54,000, confidence "
    "55%. Wrong if: ETF outflows exceed $500m in any week before "
    "Christmas, or a daily close below $42,000."
)


def validate_line(text):
    """Entry must be 1-800 UTF-8 characters, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if len(text) > 800:
        raise ValueError(f"entry is {len(text)} chars, over the 800 limit")
    text.encode("utf-8")
    return text


def main():
    text = validate_line(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Re-read verification: confirm what was written is what we validated.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == text, "re-read mismatch"
    assert 1 <= len(written) <= 800, "length out of range on re-read"
    print(f"Wrote {path}: {len(written)} chars, valid.")


if __name__ == "__main__":
    raise SystemExit(main())
