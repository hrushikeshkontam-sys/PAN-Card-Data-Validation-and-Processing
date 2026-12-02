"""Revised exercise validator for synthetic practice data; not official PAN authentication."""
from pathlib import Path
import argparse
import re
import pandas as pd

def sequential(segment):
    return all(ord(b) - ord(a) == 1 for a, b in zip(segment, segment[1:]))

def valid(pan):
    if not re.fullmatch(r"[A-Z]{5}[0-9]{4}[A-Z]", pan):
        return False
    for segment in (pan[:5], pan[5:9]):
        if any(a == b for a, b in zip(segment, segment[1:])) or sequential(segment):
            return False
    return True

def main():
    root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=root / "data/synthetic_demo.csv")
    parser.add_argument("--output", type=Path, default=root / "reports/demo_results.xlsx")
    args = parser.parse_args()
    raw = pd.read_csv(args.input) if args.input.suffix.lower() == ".csv" else pd.read_excel(args.input)
    cleaned = raw["Pan_Numbers"].astype("string").str.strip().str.upper()
    nonblank = cleaned.dropna().loc[lambda s: s.ne("")]
    unique = nonblank.drop_duplicates()
    result = unique.to_frame(name="Pan_Numbers")
    result["Status"] = unique.map(lambda p: "Valid" if valid(p) else "Invalid")
    summary = pd.DataFrame([{"Total": len(raw), "Valid": int(result.Status.eq("Valid").sum()), "Invalid": int(result.Status.eq("Invalid").sum()), "Blank_or_null": len(raw)-len(nonblank), "Duplicates_removed": len(nonblank)-len(unique)}])
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with pd.ExcelWriter(args.output) as writer:
        result.to_excel(writer, sheet_name="Validation", index=False)
        summary.to_excel(writer, sheet_name="Summary", index=False)
    print(summary.to_string(index=False))

if __name__ == "__main__":
    main()
