from pydantic import BaseModel, Field


class ExpenseCreate(BaseModel):
    description: str = Field(min_length=3, max_length=100)
    amount: float = Field(gt=0)
    category: str

class ExpenseResponse(BaseModel):
    id: int
    description: str
    amount: float
    category: str

from fastapi import FastAPI

app = FastAPI()

expenses = []


@app.post(
    "/expenses",
    response_model=ExpenseResponse,
    status_code=201
)
async def create_expense(expense: ExpenseCreate):

    new_expense = {
        "id": len(expenses) + 1,
        **expense.model_dump(),
        "internal_note": "Internal data"
    }

    expenses.append(new_expense)

    return new_expense

@app.get(
    "/expenses",
    response_model=list[ExpenseResponse]
)
async def get_expenses():

    return expenses