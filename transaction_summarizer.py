import csv
import json
import argparse
from collections import defaultdict


def load_rules(path):
    """Load category rules from a JSON file."""
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def categorize(description, rules):
    """
    Categorize a transaction based on its description.

    The first matching category (keyword contained in description)
    is used. If nothing matches, returns 'Uncategorized'.
    """
    desc = description.lower()
    for category, keywords in rules.items():
        for kw in keywords:
            if kw.lower() in desc:
                return category
    return "Uncategorized"


def summarize_transactions(input_csv, rules_path, output_csv=None):
    """
    Read transactions from a CSV, categorize them, and compute totals
    per category. Optionally write a summary CSV.
    """
    rules = load_rules(rules_path)
    totals = defaultdict(float)
    counts = defaultdict(int)

    with open(input_csv, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        required_cols = {"date", "description", "amount"}
        if not required_cols.issubset(reader.fieldnames):
            raise ValueError(f"Input CSV must contain columns: {required_cols}")

        for row in reader:
            try:
                amount = float(row["amount"])
            except ValueError:
                continue

            category = categorize(row["description"], rules)
            totals[category] += amount
            counts[category] += 1

    summary_rows = []
    for category, total in totals.items():
        summary_rows.append(
            {
                "category": category,
                "total_amount": round(total, 2),
                "transaction_count": counts[category],
            }
        )

    summary_rows.sort(key=lambda r: abs(r["total_amount"]), reverse=True)

    if output_csv:
        with open(output_csv, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(
                f, fieldnames=["category", "total_amount", "transaction_count"]
            )
            writer.writeheader()
            writer.writerows(summary_rows)

    return summary_rows


def main():
    parser = argparse.ArgumentParser(
        description="Summarize bank transactions by category using simple keyword rules."
    )
    parser.add_argument(
        "--input", "-i", required=True, help="Path to input CSV file with transactions."
    )
    parser.add_argument(
        "--rules", "-r", required=True, help="Path to JSON file with category rules."
    )
    parser.add_argument(
        "--output",
        "-o",
        help="Optional path to write summary CSV (e.g. summary.csv).",
    )

    args = parser.parse_args()

    summary_rows = summarize_transactions(args.input, args.rules, args.output)

    print("\nCategory summary:")
    print(f"{'Category':25} {'Total Amount':>15} {'Count':>8}")
    print("-" * 52)
    for row in summary_rows:
        print(
            f"{row['category']:25} "
            f"{row['total_amount']:15.2f} "
            f"{row['transaction_count']:8d}"
        )


if __name__ == "__main__":
    main()