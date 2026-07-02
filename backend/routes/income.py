from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from models import Income
from schemas import IncomeCreate
from fastapi import HTTPException

router = APIRouter()

@router.post("/income")
def add_income(income: IncomeCreate, db: Session = Depends(get_db)):

    new_income = Income(
        user_id=income.user_id,
        source=income.source,
        amount=income.amount,
        date=income.date
    )

    db.add(new_income)
    db.commit()
    db.refresh(new_income)

    return {
        "message": "Income added successfully",
        "income_id": new_income.id
    }

@router.get("/income")
def get_income(db: Session = Depends(get_db)):
    incomes = db.query(Income).all()

    return incomes

@router.get("/income/{user_id}")
def get_income(user_id: int, db: Session = Depends(get_db)):

    income_list = db.query(Income).filter(
        Income.user_id == user_id
    ).all()

    return income_list

@router.delete("/income/{income_id}")
def delete_income(income_id: int, db: Session = Depends(get_db)):

    income = db.query(Income).filter(
        Income.id == income_id
    ).first()

    if not income:
        raise HTTPException(status_code=404, detail="Income not found")

    db.delete(income)
    db.commit()

    return {
        "message": "Income deleted successfully"
    }