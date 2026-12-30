from pydantic import BaseModel, Field


class ExpenseCreate(BaseModel):
    description: str = Field(min_length=3, max_length=100)
    amount: float = Field(gt=0)
    category: str


from fastapi import FastAPI

app = FastAPI()

expenses = []


@app.post("/expenses")
async def create_expense(expense: ExpenseCreate):

    new_expense = {
        "id": len(expenses) + 1,
        **expense.model_dump()
    }

    expenses.append(new_expense)

    return new_expense