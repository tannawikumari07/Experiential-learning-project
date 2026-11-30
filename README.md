# Personal Expense Tracker
**A Python-Based System for Recording, Categorising, and Analysing Personal Spending**

* **Course:** Computational Thinking and Programming (ODD Semester 2026–27)
* **Milestone:** Milestone 2 & Experiential Learning Activities 3–7
* **Batch / Section:** Batch 77, 78 | Section 39

---

## 👥 Team Members

| Name | Enrolment Number |
| :--- | :--- |
| Dilshan Singh | S26CSEU2824 |
| Prapti Agarwal | S26CSEU2809 |
| Ragani Kumari | S26CSEU2800 |
| Tannawi Kumari | S26CSEU2810 |

---

## 📌 Project Overview
The **Personal Expense Tracker** is an offline, menu-driven Python command-line application designed to help individuals track everyday expenses consistently. It organises transactions into categories, validates user inputs, generates total and category-wise spending summaries, filters records by date or category, and compares current-month spending against a saved monthly budget.

### ✨ Key Features
* **Expense Entry & Validation:** Records date (`YYYY-MM-DD`), description, category, amount, and optional notes with strict input validation.
* **Persistent Storage:** Automatically saves transactions in `expenses.csv` and monthly budget limits in `budget.json`.
* **Expense History & Filtering:** View all transactions sorted by date or filter by category and inclusive date ranges.
* **Spending Summaries:** Calculates total spending, category-wise breakdowns (sorted highest to lowest), and identifies the highest-spending category.
* **Monthly Budget Tracking:** Set/update a monthly budget and check remaining balance or overspending alerts.
* **Automated Unit Testing:** Includes an 11-test suite (`test_expense_tracker.py`) verifying validation rules, calculations, and filters.

---

## 🛠️ Tools & Technologies
* **Language:** Python 3.8+
* **Standard Libraries:** `csv`, `json`, `datetime`, `pathlib`, `collections` (`defaultdict`), `math` (`isfinite`), `unittest`

---

## 📂 Repository Structure
* `expense_tracker.py` — Main menu-driven Python application.
* `test_expense_tracker.py` — Automated unit test suite (11 test cases).
* `Personal_Expense_Tracker_Final_Report_v2.pdf` — Milestone 2 Project Report.
* `Experiential_Learning_Activities_3_to_7_Personal_Expense_Tracker.pdf` — Companion report covering Activities 3–7.

---

## 🚀 How to Run the Project
1. **Clone or download** this repository to your local machine.
2. Open a terminal in the project folder.
3. Run the application:
   ```bash
   python expense_tracker.py
   ```
4. Follow the on-screen menu options (`1–6`) to add expenses, view history, check summaries, filter records, or manage your monthly budget.

### 🧪 Running Automated Tests
To execute the unit test suite (`11` test cases), run:
```bash
python -m unittest -v
```

