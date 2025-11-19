
## **1. Project Overview**

This project is a small web application that analyzes bank transactions from a CSV file.
The user uploads a CSV containing their transaction history, and the app automatically categorizes each transaction based on predefined rules. It then displays a summary showing:

* Total spending per category
* Number of transactions in each category
* Positive (income) and negative (expenses) amounts

The goal of the project was to demonstrate file handling, data processing, and simple web development using Python.

---

## **2. How the App Works**

1. The user uploads a CSV file through the web interface.
2. The backend (Flask) reads the CSV using Python’s `csv.DictReader`.
3. A custom function applies matching rules from a JSON config file to categorize each row.
4. Transactions are grouped by category, totals are calculated, and results are returned to the page.
5. The summary appears in a clean HTML table.

---

## **3. What I Built**

* A **Flask** backend that handles file uploads and processes CSV data
* A **categorization system** based on simple rule matching stored in a JSON file
* A **Bootstrap-styled web interface** (HTML + Jinja2 templates)
* Error handling for missing/incorrect CSV formats
* Example CSV files to test the app

---

## **4. File Requirements**

The uploaded CSV must use **these exact column names**:

```
date,description,amount
```

Example:

```
date,description,amount
2025-01-01,Uber Ride,-12.50
2025-01-02,Salary,2500.00
```

* `date` → transaction date
* `description` → text used to identify the category
* `amount` → positive = income, negative = expense

---

## **5. Main Project Files**

```
bank-categorizer/
│
├── app.py                     # Main Flask app, routes + file handling
├── templates/
│   └── index.html             # Web page template
├── rules_example.json         # Categorization rules
├── transaction_summarizer.py  # Logic to categorize descriptions
├── example_transactions.csv   # Sample input data
└── README.md
```

---

## **6. How to Run the App**

1. Install Flask:

   ```bash
   pip install flask
   ```

2. Run the app:

   ```bash
   python3 app.py
   ```

3. Open the link shown in the terminal (usually):

   ```
   http://127.0.0.1:5001
   ```

4. Upload a CSV file and the summary will appear.

---

## **7. What I Learned**

* How to build a simple web app using Flask
* How to handle file uploads in Python
* How to read and validate CSV data
* How to use JSON as a configuration file for rule-based logic
* How to render results dynamically using Jinja2
* How to structure a small but functional full-stack project

---

## **8. Possible Extensions**

If I continue the project, I could add:

* Graphs and charts showing spending (using Chart.js)
* More advanced categorization (e.g., with machine learning)
* User-editable categorization rules
* Ability to export the summary as PDF or CSV
* Multi-user sessions and account logins
