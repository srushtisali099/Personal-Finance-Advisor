from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from services.finance_core import get_user_financial_data

router = APIRouter()


# ===========================
# DASHBOARD API (FINAL CLEAN)
# ===========================
@router.get("/dashboard/{user_id}")
def dashboard(user_id: int, db: Session = Depends(get_db)):

    # ---------------------------
    # SINGLE SOURCE OF TRUTH
    # ---------------------------
    data = get_user_financial_data(user_id)

    total_income = data["income"]
    total_expense = data["total_expense"]

    # ---------------------------
    # SAFETY
    # ---------------------------
    if total_income is None:
        total_income = 0

    if total_expense is None:
        total_expense = 0

    # ---------------------------
    # CALCULATION
    # ---------------------------
    savings = total_income - total_expense

    return {
        "total_income": round(total_income, 2),
        "total_expense": round(total_expense, 2),
        "savings": round(savings, 2)
    }