from fastapi import FastAPI

from database import engine, Base
from routes.users import router as user_router
from routes.income import router as income_router
from routes.expense import router as expense_router
from routes.dashboard import router as dashboard_router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # For development only
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)

app.include_router(user_router)
app.include_router(income_router)
app.include_router(expense_router)
app.include_router(dashboard_router)


@app.get("/")
def home():
    return {
        "message": "Finance AI Backend Running"
    }