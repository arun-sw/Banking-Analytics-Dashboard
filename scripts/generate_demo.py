"""Create a reproducible, completely fictional banking dataset (no source records)."""
import csv
from pathlib import Path

FIELDS = ["Customer ID","Region","Segment","Age","Year Joined","Income","Loan Balance","Deposit Balance","Credit Balance","Risk Score"]
REGIONS = ["North", "South", "East", "West"]
SEGMENTS = ["Retail", "Premium", "Business"]

def make_row(i):
    def mix(a, b, m):
        return (i*a+b) % m
    income = 30000 + mix(719,13,170000)
    return [
        f"DEMO-{i:04d}", REGIONS[mix(73,11,4)], SEGMENTS[mix(29,17,3)],
        18+mix(37,3,63), 2017+mix(43,2,10), income,
        income*(20+mix(139,17,180))//100,
        income*(15+mix(113,31,115))//100,
        500+mix(283,19,11500), 1+mix(17,7,5)
    ]

def main():
    path = Path(__file__).resolve().parents[1] / "data" / "synthetic" / "Banking_Demo.csv"
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(FIELDS)
        writer.writerows(make_row(i) for i in range(1,3001))
    print(f"Created 3,000 fictional records at {path}")

if __name__ == "__main__":
    main()
