"""Produce aggregate-only banking analysis from an authorized local CSV."""
import argparse
import csv
import json
from collections import defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path

FIELDS = (
    "Bank Loans", "Business Lending", "Credit Card Balance", "Bank Deposits",
    "Checking Accounts", "Saving Accounts", "Foreign Currency Account",
    "Estimated Income", "Superannuation Savings",
)
GROUPS = ("Nationality", "Loyalty Classification")
MIN_GROUP_SIZE = 10

def summarize(path):
    totals = {field: Decimal(0) for field in FIELDS}
    grouped = {field: defaultdict(lambda: {
        "count": 0, "loan": Decimal(0), "deposit": Decimal(0), "credit": Decimal(0)
    }) for field in GROUPS}
    rows = 0
    with Path(path).open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        fields = reader.fieldnames or []
        missing = set(FIELDS + GROUPS) - set(fields)
        if missing:
            raise ValueError("Missing columns: " + ", ".join(sorted(missing)))
        for row in reader:
            values = {}
            for key in FIELDS:
                try:
                    value = Decimal(row[key].strip())
                except (AttributeError, InvalidOperation, TypeError):
                    raise ValueError(f"Invalid quantity in {key}, row {rows + 2}") from None
                if not value.is_finite():
                    raise ValueError(f"Non-finite quantity in {key}, row {rows + 2}")
                values[key] = value
                totals[key] += value
            for key in GROUPS:
                group = grouped[key][row[key].strip() or "Unknown"]
                group["count"] += 1
                group["loan"] += values["Bank Loans"]
                group["deposit"] += values["Bank Deposits"]
                group["credit"] += values["Credit Card Balance"]
            rows += 1

    def amount(number):
        return float(number.quantize(Decimal("0.01")))

    def safe_groups(key, include_credit=False):
        out = []
        for name, values in sorted(grouped[key].items(), key=lambda i: -i[1]["count"]):
            if values["count"] < MIN_GROUP_SIZE:
                continue
            item = {"name": name, "count": values["count"],
                    "loan": amount(values["loan"]), "deposit": amount(values["deposit"])}
            if include_credit:
                item["credit"] = amount(values["credit"])
            out.append(item)
        return out

    return {"rows": rows, "columns": len(fields),
            "totals": {key: amount(value) for key, value in totals.items()},
            "nationality": safe_groups("Nationality"),
            "loyalty": safe_groups("Loyalty Classification", include_credit=True)}

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", help="Path to a locally authorized banking CSV")
    args = parser.parse_args()
    print(json.dumps(summarize(args.csv_path), indent=2))
