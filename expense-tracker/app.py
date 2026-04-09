from typing import Literal
from floom import app, db, save_json


def _init_db():
    db.execute(
        "CREATE TABLE IF NOT EXISTS expenses "
        "(id INTEGER PRIMARY KEY AUTOINCREMENT, "
        "description TEXT, amount REAL, category TEXT, "
        "created_at DATETIME DEFAULT CURRENT_TIMESTAMP)"
    )


@app.action
def add_expense(
    description: str,
    amount: float,
    category: Literal["food", "transport", "housing", "entertainment", "other"] = "other",
) -> dict:
    """Log a new expense."""
    _init_db()
    db.execute(
        "INSERT INTO expenses (description, amount, category) VALUES (?, ?, ?)",
        (description, amount, category),
    )
    return {"status": "added", "description": description, "amount": amount, "category": category}


@app.action(name="query")
def query_expenses(
    category: Literal["all", "food", "transport", "housing", "entertainment", "other"] = "all",
) -> dict:
    """Query expenses, optionally filtered by category."""
    _init_db()
    if category == "all":
        rows = db.execute("SELECT * FROM expenses ORDER BY created_at DESC").fetchall()
    else:
        rows = db.execute(
            "SELECT * FROM expenses WHERE category = ? ORDER BY created_at DESC",
            (category,),
        ).fetchall()

    expenses = [dict(r) for r in rows]
    total = sum(e["amount"] for e in expenses)
    save_json("expenses.json", {"expenses": expenses, "total": total})
    return {"expenses": expenses, "total": total, "count": len(expenses)}
