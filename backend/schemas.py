from pydantic import BaseModel
from datetime import date

class UserCreate(BaseModel):
    name: str
    email: str
    password: str


class UserLogin(BaseModel):
    email: str
    password: str

class IncomeCreate(BaseModel):
    user_id: int
    source: str
    amount: float
    date: date

class ExpenseCreate(BaseModel):
    user_id: int
    category: str
    description: str
    amount: float
    date: date