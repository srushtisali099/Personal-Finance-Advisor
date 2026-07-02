from sqlalchemy import text
from database import SessionLocal


# ==============================
# SINGLE SOURCE OF TRUTH ENGINE
# ==============================

def get_user_financial_data(user_id: int):

    db = SessionLocal()

    try:

        # -------------------------
        # TOTAL INCOME
        # -------------------------
        income_query = text("""
            SELECT COALESCE(SUM(amount), 0)
            FROM income
            WHERE user_id = :user_id
        """)

        income_result = db.execute(
            income_query,
            {"user_id": user_id}
        ).scalar()

        income = float(income_result or 0)

        # -------------------------
        # EXPENSES GROUPED
        # -------------------------
        expense_query = text("""
            SELECT category, COALESCE(SUM(amount), 0)
            FROM expense
            WHERE user_id = :user_id
            GROUP BY category
        """)

        rows = db.execute(
            expense_query,
            {"user_id": user_id}
        ).fetchall()

        # -------------------------
        # NORMALIZE EXPENSES
        # -------------------------
        expenses = {
            "Rent": 0,
            "Food": 0,
            "Shopping": 0,
            "Utilities": 0,
            "Travel": 0,
            "Entertainment": 0,
            "Health": 0,
            "Other": 0
        }

        for category, amount in rows:

            if not category:
                continue

            key = category.strip().title()

            if key in expenses:
                expenses[key] += float(amount or 0)
            else:
                expenses["Other"] += float(amount or 0)

        # -------------------------
        # TOTAL EXPENSE (TRUSTED SUM)
        # -------------------------
        total_expense = sum(expenses.values())

        # -------------------------
        # SAFETY FIX (IMPORTANT)
        # -------------------------
        if total_expense < 0:
            total_expense = 0

        if income < 0:
            income = 0

        # -------------------------
        # FINAL OUTPUT
        # -------------------------
        return {
            "income": income,
            "expenses": expenses,
            "total_expense": total_expense
        }

    finally:
        db.close()