from fastapi import FastAPI

from routers.expenses import router as expenses_router


app = FastAPI(
    title="Expense Management API",
    version="1.0.0"
)

app.include_router(expenses_router)


@app.get("/health")
async def health_check():
    return {"status": "healthy"}