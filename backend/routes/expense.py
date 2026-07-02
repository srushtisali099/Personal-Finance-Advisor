# from fastapi import APIRouter, Depends
# from sqlalchemy.orm import Session

# from database import get_db
# from models import Expense
# from schemas import ExpenseCreate
# from sqlalchemy import func
# from fastapi import HTTPException

# router = APIRouter()


# @router.post("/expense")
# def add_expense(expense: ExpenseCreate, db: Session = Depends(get_db)):

#     new_expense = Expense(
#         user_id=expense.user_id,
#         category=expense.category,
#         description=expense.description,
#         amount=expense.amount,
#         date=expense.date
#     )

#     db.add(new_expense)
#     db.commit()
#     db.refresh(new_expense)

#     return {
#         "message": "Expense added successfully",
#         "expense_id": new_expense.id
#     }

# @router.get("/expense")
# def get_expense(db: Session = Depends(get_db)):
#     expenses = db.query(Expense).all()

#     return expenses

# @router.get("/expense/category-summary")
# def category_summary(db: Session = Depends(get_db)):

#     summary = (
#         db.query(
#             Expense.category,
#             func.sum(Expense.amount).label("total")
#         )
#         .group_by(Expense.category)
#         .all()
#     )

#     return [
#         {
#             "category": item.category,
#             "total": item.total
#         }
#         for item in summary
#     ]

# @router.get("/expense/{user_id}")
# def get_expenses(user_id: int, db: Session = Depends(get_db)):

#     expenses = db.query(Expense).filter(
#         Expense.user_id == user_id
#     ).all()

#     return expenses

# @router.delete("/expense/{expense_id}")
# def delete_expense(expense_id: int, db: Session = Depends(get_db)):

#     expense = db.query(Expense).filter(
#         Expense.id == expense_id
#     ).first()

#     if not expense:
#         raise HTTPException(status_code=404, detail="Expense not found")

#     db.delete(expense)
#     db.commit()

#     return {
#         "message": "Expense deleted successfully"
#     }

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func

from database import get_db
from models import Expense
from schemas import ExpenseCreate

router = APIRouter()


# =========================
# ADD EXPENSE
# =========================
@router.post("/expense")
def add_expense(expense: ExpenseCreate, db: Session = Depends(get_db)):

    new_expense = Expense(
        user_id=expense.user_id,
        category=expense.category.strip().title(),
        description=expense.description,
        amount=float(expense.amount),
        date=expense.date
    )

    db.add(new_expense)
    db.commit()
    db.refresh(new_expense)

    return {
        "message": "Expense added successfully",
        "expense_id": new_expense.id
    }


# =========================
# GET EXPENSES (FIXED - USER ONLY)
# =========================
@router.get("/expense/{user_id}")
def get_expenses(user_id: int, db: Session = Depends(get_db)):

    expenses = db.query(Expense).filter(
        Expense.user_id == user_id
    ).all()

    return expenses


# =========================
# DELETE EXPENSE
# =========================
@router.delete("/expense/{expense_id}")
def delete_expense(expense_id: int, db: Session = Depends(get_db)):

    expense = db.query(Expense).filter(
        Expense.id == expense_id
    ).first()

    if not expense:
        raise HTTPException(status_code=404, detail="Expense not found")

    db.delete(expense)
    db.commit()

    return {
        "message": "Expense deleted successfully"
    }


# =========================
# CATEGORY SUMMARY (FIXED - USER WISE OPTIONAL)
# =========================
@router.get("/expense/category-summary/{user_id}")
def category_summary(user_id: int, db: Session = Depends(get_db)):

    summary = (
        db.query(
            Expense.category,
            func.sum(Expense.amount).label("total")
        )
        .filter(Expense.user_id == user_id)   # 🔥 FIXED
        .group_by(Expense.category)
        .all()
    )

    return [
        {
            "category": item.category,
            "total": float(item.total)
        }
        for item in summary
    ]
