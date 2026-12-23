
from flask import Flask, request, redirect, url_for
from collections import defaultdict
from html import escape

app = Flask(__name__)

expenses = []


@app.route("/", methods=["GET", "POST"])
def home():

    # Add Expense
    if request.method == "POST":

        description = request.form.get("description", "").strip()
        amount = request.form.get("amount", "").strip()
        category = request.form.get("category", "").strip()
        date = request.form.get("date", "").strip()

        if description and amount and category and date:

            try:
                amount = float(amount)

                if amount > 0:
                    expenses.append({
                        "description": description,
                        "amount": amount,
                        "category": category,
                        "date": date
                    })

            except ValueError:
                pass

        return redirect("/")

    # Calculate Total Expenses
    total = sum(e["amount"] for e in expenses)

    # Category-wise Summary
    category_summary = defaultdict(float)

    for expense in expenses:
        category_summary[expense["category"]] += expense["amount"]

    # Monthly Summary
    monthly_summary = defaultdict(float)

    for expense in expenses:
        month = expense["date"][:7]
        monthly_summary[month] += expense["amount"]

    # Display All Expenses
    expense_items = ""

    for expense in expenses:

        expense_items += f"""
        <tr>
            <td>{escape(expense['description'])}</td>
            <td>₹{expense['amount']:.2f}</td>
            <td>{escape(expense['category'])}</td>
            <td>{escape(expense['date'])}</td>
        </tr>
        """

    if not expense_items:
        expense_items = """
        <tr>
            <td colspan="4">No expenses added yet.</td>
        </tr>
        """

    # Category Summary Display
    category_items = ""

    for category, amount in category_summary.items():

        category_items += f"""
        <li>
            {escape(category)}: ₹{amount:.2f}
        </li>
        """

    if not category_items:
        category_items = "<li>No category data available.</li>"

    # Monthly Summary Display
    monthly_items = ""

    for month, amount in monthly_summary.items():

        monthly_items += f"""
        <li>
            {escape(month)}: ₹{amount:.2f}
        </li>
        """

    if not monthly_items:
        monthly_items = "<li>No monthly data available.</li>"

    # HTML Output
    return f"""
    <html>

    <head>

        <title>Expense Tracker</title>

        <link rel="stylesheet"
        href="{url_for('static', filename='style.css')}">

    </head>

    <body>

        <h1>Expense Tracker</h1>

        <h2>Add Expense</h2>

        <form method="post">

            <input name="description"
            placeholder="Expense description" required>

            <br><br>

            <input name="amount"
            type="number"
            step="0.01"
            min="0.01"
            placeholder="Amount" required>

            <br><br>

            <select name="category" required>

                <option value="">Select Category</option>
                <option value="Food">Food</option>
                <option value="Travel">Travel</option>
                <option value="Shopping">Shopping</option>
                <option value="Education">Education</option>
                <option value="Other">Other</option>

            </select>

            <br><br>

            <input name="date" type="date" required>

            <br><br>

            <button type="submit">Add Expense</button>

        </form>

        <hr>

        <h2>Total Expenses</h2>

        <h3>₹{total:.2f}</h3>

        <hr>

        <h2>All Expenses</h2>

        <table border="1" cellpadding="10">

            <tr>
                <th>Description</th>
                <th>Amount</th>
                <th>Category</th>
                <th>Date</th>
            </tr>

            {expense_items}

        </table>

        <hr>

        <h2>Category-wise Summary</h2>

        <ul>
            {category_items}
        </ul>

        <hr>

        <h2>Monthly Summary</h2>

        <ul>
            {monthly_items}
        </ul>

    </body>

    </html>
    """


if __name__ == "__main__":

    app.run(host="127.0.0.1", port=5000, debug=True)
