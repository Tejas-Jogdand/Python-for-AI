from typing import Annotated

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status
)

from schemas import ExpenseCreate, ExpenseResponse
from dependencies import get_expense_store


router = APIRouter(
    prefix="/expenses",
    tags=["Expenses"]
)


ExpenseStore = Annotated[
    list[dict],
    Depends(get_expense_store)
]


@router.get(
    "",
    response_model=list[ExpenseResponse]
)
async def get_expenses(expenses: ExpenseStore):
    return expenses


@router.get(
    "/{expense_id}",
    response_model=ExpenseResponse
)
async def get_expense(
    expense_id: int,
    expenses: ExpenseStore
):

    for expense in expenses:
        if expense["id"] == expense_id:
            return expense

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Expense not found"
    )


@router.post(
    "",
    response_model=ExpenseResponse,
    status_code=status.HTTP_201_CREATED
)
async def create_expense(
    expense: ExpenseCreate,
    expenses: ExpenseStore
):

    new_expense = {
        "id": max(
            (item["id"] for item in expenses),
            default=0
        ) + 1,
        **expense.model_dump()
    }

    expenses.append(new_expense)

    return new_expense 