from typing import Annotated
from fastapi import APIRouter, Depends

from dependencies import get_expense_store

#Router
router = APIRouter(
    prefix="/expenses",
    tags=["Expenses"]
)

#Dependency injection
@router.get("")
async def get_expenses(
    expense_store: Annotated[
        list[dict],
        Depends(get_expense_store)
    ]
):
    return expense_store

from fastapi import HTTPException, status

#Error handling
@router.get("/{expense_id}")
async def get_expense_by_id(
    expense_id: int,
    expense_store: Annotated[
        list[dict],
        Depends(get_expense_store)
    ]
):

    for expense in expense_store:

        if expense["id"] == expense_id:
            return expense

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Expense {expense_id} not found"
    )

