from flask import Flask, render_template, request
from io import TextIOWrapper
import csv
import json
from collections import defaultdict

# We reuse the *same* categorization logic as your CLI
from transaction_summarizer import categorize  # import the function you already wrote

app = Flask(__name__)

print(">>> TEMPLATE FOLDER:", app.template_folder)
print(">>> ABSOLUTE PATH:", __file__)


def load_rules(path="rules_example.json"):
    """Load category rules from the existing JSON file."""
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def summarize_uploaded_file(csv_file, rules_path="rules_example.json"):
    """
    Summarize an uploaded CSV file (FileStorage) using your existing rules.
    Returns a list of dicts: {category, total_amount, transaction_count}.
    """
    rules = load_rules(rules_path)
    totals = defaultdict(float)
    counts = defaultdict(int)

    # csv_file is a Werkzeug FileStorage object → wrap it for csv.DictReader
    wrapper = TextIOWrapper(csv_file, encoding="utf-8")
    reader = csv.DictReader(wrapper)

    required_cols = {"date", "description", "amount"}
    if not required_cols.issubset(reader.fieldnames or []):
        raise ValueError(f"CSV must contain columns: {required_cols}")

    for row in reader:
        try:
            amount = float(row["amount"])
        except (ValueError, TypeError):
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
    return summary_rows


@app.route("/", methods=["GET", "POST"])
def index():
    summary = None
    error = None

    if request.method == "POST":
        uploaded = request.files.get("transactions")

        if not uploaded or uploaded.filename == "":
            error = "Please upload a CSV file."
        else:
            try:
                summary = summarize_uploaded_file(uploaded.stream)
            except Exception as e:
                error = f"Error processing file: {e}"

    return render_template("index.html", summary=summary, error=error)


if __name__ == "__main__":
    print(">>> STARTING BANK CATEGORIZER ON PORT 5001")
    app.run(debug=True, port=5001)

