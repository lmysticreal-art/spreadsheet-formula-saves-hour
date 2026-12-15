#!/usr/bin/env python3
"""Write the make.fun entry: one Google Sheets formula that totals
every customer from raw orders, with example, when-to-use, checklist."""
import os

ENTRY = """One Paste, Every Customer Total (Google Sheets)

Raw orders in A:B, header row 1: A Customer, B Amount. Paste in D1; every total appears, biggest first, no pivot to rebuild:
=LET(c,UNIQUE(FILTER(A2:A,A2:A<>"")),SORT(HSTACK(c,MAP(c,LAMBDA(x,SUMIF(A2:A,x,B2:B)))),2,FALSE))

Example input (Customer, Amount):
Ana 120
Ben 80
Ana 30
Cia 200
Ben (blank)
Result from D1:
Cia 200
Ana 150
Ben 80

When: month-end per-customer totals from raw orders, ranked for invoicing and commissions, without rebuilding a pivot or dragging SUMIF down hundreds of rows.

Error checklist:
- Amount stored as text is silently ignored by SUMIF and the total looks short: retype it as a plain number.
- A blank-customer row is dropped on purpose; fill the name in or that money vanishes from every total.
- #REF! means cells below or right of D1 are occupied: clear the spill area and the table flows again.
- "Ana " with a trailing space counts as a different customer: trim names before pasting new orders."""


CAP = 1000  # gate: /output/entry.txt must be 1..1000 UTF-8 chars


def validate(text):
    assert 1 <= len(text) <= CAP, f"entry is {len(text)} chars, cap {CAP}"
    assert text.strip(), "entry is only white space"
    formula = '=LET(c,UNIQUE(FILTER(A2:A,A2:A<>"")),SORT(HSTACK(c,MAP(c,LAMBDA(x,SUMIF(A2:A,x,B2:B)))),2,FALSE))'
    assert formula in text, "copy-paste formula missing"
    # Example arithmetic, simulated: Ana 120+30, Ben 80 (+blank), Cia 200.
    rows = [("Ana", 120), ("Ben", 80), ("Ana", 30), ("Cia", 200), ("Ben", None)]
    totals = {}
    for name, amount in rows:
        if name and amount is not None:
            totals[name] = totals.get(name, 0) + amount
    ranked = sorted(totals.items(), key=lambda kv: -kv[1])
    assert ranked == [("Cia", 200), ("Ana", 150), ("Ben", 80)], ranked
    for line in ("Cia 200", "Ana 150", "Ben 80"):
        assert line in text, f"example result line missing: {line}"
    # One named tool, no slash-choice wording anywhere in the entry.
    assert "Google Sheets" in text and "Excel" not in text
    assert "/" not in text, "slash-choice wording found"
    # All four required parts present.
    assert "Example input" in text and "Result from D1:" in text
    assert "\nWhen:" in text, "when-to-use line missing"
    assert "Error checklist:" in text
    for trap in ("stored as text", "blank-customer", "#REF!", "trailing space"):
        assert trap in text, f"checklist trap missing: {trap}"


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"wrote {path}: {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
