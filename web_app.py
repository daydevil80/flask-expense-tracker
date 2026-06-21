from flask import Flask, redirect, render_template, request, url_for

from db import get_connection, setup_database


app = Flask(__name__)


def get_transactions(category=None):
    if category:
        query = """
        SELECT id, title, amount, category, transaction_type, created_at
        FROM transactions
        WHERE LOWER(category) = LOWER(%s)
        ORDER BY created_at DESC;
        """
        params = (category,)
    else:
        query = """
        SELECT id, title, amount, category, transaction_type, created_at
        FROM transactions
        ORDER BY created_at DESC;
        """
        params = ()

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(query, params)
            return cursor.fetchall()


def get_summary():
    query = """
    SELECT
        COALESCE(SUM(CASE WHEN transaction_type = 'income' THEN amount ELSE 0 END), 0),
        COALESCE(SUM(CASE WHEN transaction_type = 'expense' THEN amount ELSE 0 END), 0)
    FROM transactions;
    """

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(query)
            total_income, total_expense = cursor.fetchone()

    return {
        "income": total_income,
        "expense": total_expense,
        "balance": total_income - total_expense,
    }


@app.route("/")
def index():
    category = request.args.get("category", "").strip()
    transactions = get_transactions(category if category else None)
    summary = get_summary()
    return render_template(
        "index.html",
        transactions=transactions,
        summary=summary,
        category=category,
    )


@app.route("/add", methods=["POST"])
def add_transaction():
    title = request.form.get("title", "").strip()
    amount = request.form.get("amount", "").strip()
    category = request.form.get("category", "").strip()
    transaction_type = request.form.get("transaction_type", "").strip()

    if (
        not title
        or not amount
        or not category
        or transaction_type not in ["income", "expense"]
    ):
        return redirect(url_for("index"))

    try:
        amount_value = float(amount)
    except ValueError:
        return redirect(url_for("index"))

    if amount_value <= 0:
        return redirect(url_for("index"))

    query = """
    INSERT INTO transactions (title, amount, category, transaction_type)
    VALUES (%s, %s, %s, %s);
    """

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(query, (title, amount_value, category, transaction_type))

    return redirect(url_for("index"))


@app.route("/delete/<int:transaction_id>", methods=["POST"])
def delete_transaction(transaction_id):
    query = "DELETE FROM transactions WHERE id = %s;"

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(query, (transaction_id,))

    return redirect(url_for("index"))


if __name__ == "__main__":
    setup_database()
    app.run(debug=True)
