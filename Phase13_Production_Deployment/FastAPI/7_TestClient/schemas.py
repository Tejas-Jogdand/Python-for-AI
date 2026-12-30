from pydantic import BaseModel, Field


class ExpenseCreate(BaseModel):
    description: str = Field(min_length=3)
    amount: float = Field(gt=0)
    category: str


class ExpenseResponse(ExpenseCreate):
    id: int