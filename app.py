
from flask import Flask, request, redirect
from markupsafe import escape
from datetime import datetime

app = Flask(__name__)

expenses = []

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        amount = request.form.get("amount", "").strip()
        category = request.form.get("category", "Other")

        try:
            amount = float(amount)

            if name and 0 < amount < float("inf"):
                expenses.append({
                    "name": name,
                    "amount": amount,
                    "category": category,
                    "date": datetime.now().strftime("%d %b %Y")
                })
        except ValueError:
            pass

        return redirect("/")

    total = sum(e["amount"] for e in expenses)
    count = len(expenses)

    items = ""

    for i, e in enumerate(reversed(expenses)):
        index = len(expenses) - 1 - i

        items += f"""
        <tr>
            <td>
                <div class="expense-name">{escape(e['name'])}</div>
                <div class="small">{escape(e['date'])}</div>
            </td>
            <td><span class="category">{escape(e['category'])}</span></td>
            <td class="amount">₹{e['amount']:,.2f}</td>
            <td>
                <a class="delete" href="/delete/{index}"
                   onclick="return confirm('Delete this expense?')">
                   Delete
                </a>
            </td>
        </tr>
        """

    if not items:
        items = """
        <tr>
            <td colspan="4" class="empty">
                No expenses yet. Add your first expense!
            </td>
        </tr>
        """

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Expense Tracker</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">

        <style>

        * {{
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }}

        body {{
            font-family: 'Segoe UI', Arial, sans-serif;
            background: #f5f6fc;
            color: #252641;
        }}

        .container {{
            max-width: 1100px;
            margin: 40px auto;
            padding: 20px;
        }}

        .header {{
            background: linear-gradient(120deg, #5145cd, #8975ef);
            color: white;
            padding: 35px;
            border-radius: 20px;
            margin-bottom: 28px;
            box-shadow: 0 10px 30px rgba(81,69,205,.2);
        }}

        .header h1 {{
            font-size: 30px;
            margin-bottom: 8px;
        }}

        .header p {{
            opacity: .85;
        }}

        .cards {{
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 20px;
            margin-bottom: 28px;
        }}

        .card {{
            background: white;
            padding: 25px;
            border-radius: 16px;
            box-shadow: 0 4px 18px rgba(0,0,0,.04);
        }}

        .card p {{
            color: #85859a;
            margin-bottom: 12px;
            font-size: 14px;
        }}

        .card h2 {{
            font-size: 28px;
            color: #5145cd;
        }}

        .section {{
            background: white;
            padding: 28px;
            border-radius: 18px;
            margin-bottom: 25px;
            box-shadow: 0 4px 18px rgba(0,0,0,.04);
        }}

        .section h2 {{
            margin-bottom: 22px;
            font-size: 21px;
        }}

        .form-grid {{
            display: grid;
            grid-template-columns: 2fr 1fr 1fr auto;
            gap: 12px;
        }}

        input, select {{
            width: 100%;
            padding: 13px;
            border: 1px solid #e3e3ee;
            border-radius: 9px;
            font-size: 14px;
            outline: none;
            background: white;
        }}

        input:focus, select:focus {{
            border-color: #7464e8;
        }}

        button {{
            background: #5145cd;
            color: white;
            border: none;
            padding: 13px 22px;
            border-radius: 9px;
            cursor: pointer;
            font-weight: bold;
        }}

        button:hover {{
            background: #392fa8;
        }}

        .table-wrapper {{
            overflow-x: auto;
        }}

        table {{
            width: 100%;
            border-collapse: collapse;
            text-align: left;
        }}

        th {{
            color: #85859a;
            font-size: 13px;
            padding: 15px 10px;
            border-bottom: 1px solid #eee;
        }}

        td {{
            padding: 18px 10px;
            border-bottom: 1px solid #f0f0f5;
            font-size: 14px;
        }}

        .expense-name {{
            font-weight: 600;
        }}

        .small {{
            font-size: 12px;
            color: #999;
            margin-top: 5px;
        }}

        .category {{
            background: #efedff;
            color: #5145cd;
            padding: 6px 11px;
            border-radius: 20px;
            font-size: 12px;
        }}

        .amount {{
            font-weight: bold;
            color: #252641;
        }}

        .delete {{
            color: #e05262;
            text-decoration: none;
            font-size: 13px;
            font-weight: 600;
        }}

        .empty {{
            text-align: center;
            color: #999;
            padding: 35px;
        }}

        footer {{
            text-align: center;
            color: #999;
            font-size: 13px;
            padding: 15px;
        }}

        @media(max-width: 750px) {{
            .form-grid {{
                grid-template-columns: 1fr;
            }}

            .cards {{
                grid-template-columns: 1fr;
            }}

            .container {{
                margin: 10px auto;
                padding: 12px;
            }}

            .header {{
                padding: 25px;
            }}

            .section {{
                padding: 18px;
            }}
        }}

        </style>
    </head>

    <body>

    <div class="container">

        <div class="header">
            <h1>💰 Expense Tracker</h1>
            <p>Manage your money. Track your expenses. Stay in control.</p>
        </div>

        <div class="cards">

            <div class="card">
                <p>💳 Total Expenses</p>
                <h2>₹{total:,.2f}</h2>
            </div>

            <div class="card">
                <p>📊 Total Transactions</p>
                <h2>{count}</h2>
            </div>

        </div>

        <div class="section">

            <h2>➕ Add New Expense</h2>

            <form method="POST" class="form-grid">

                <input type="text"
                       name="name"
                       placeholder="Expense name"
                       maxlength="100"
                       required>

                <input type="number"
                       name="amount"
                       placeholder="Amount ₹"
                       min="0.01"
                       max="1000000000"
                       step="0.01"
                       required>

                <select name="category">
                    <option>Food</option>
                    <option>Travel</option>
                    <option>Shopping</option>
                    <option>Education</option>
                    <option>Entertainment</option>
                    <option>Other</option>
                </select>

                <button type="submit">Add Expense</button>

            </form>

        </div>

        <div class="section">

            <h2>📋 Recent Transactions</h2>

            <div class="table-wrapper">
                <table>

                    <thead>
                        <tr>
                            <th>EXPENSE</th>
                            <th>CATEGORY</th>
                            <th>AMOUNT</th>
                            <th>ACTION</th>
                        </tr>
                    </thead>

                    <tbody>
                        {items}
                    </tbody>

                </table>
            </div>

        </div>

        <footer>
            Expense Tracker © 2026 | Built with Python & Flask
        </footer>

    </div>

    </body>
    </html>
    """


@app.route("/delete/<int:index>")
def delete(index):

    if 0 <= index < len(expenses):
        expenses.pop(index)

    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
