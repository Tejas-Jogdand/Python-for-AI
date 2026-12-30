from fastapi import FastAPI

# Create FastAPI application
app = FastAPI(
    title="Expense Management API",
    version="1.0.0"
)


@app.get("/")
async def root():
    return {
        "message": "Welcome to Expense Management API"
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy"
    }

@app.get("/expenses/{expense_id}")
async def get_expense(
    expense_id: int,
    include_details: bool = False
):
    return {
        "expense_id": expense_id,
        "include_details": include_details
    }

@app.get("/expenses")
async def get_expense():
    return {
    "expenses": [
        {"id": 1, "amount": 550},
        {"id": 2, "amount": 1200}
    ]
}