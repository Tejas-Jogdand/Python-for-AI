import asyncio
import time
from fastapi import FastAPI

app = FastAPI()

@app.get("/demo/async")
async def async_endpoint():

    await asyncio.sleep(3)

    return {"message": "Async completed"}


@app.get("/demo/blocking-async")
async def blocking_async_endpoint():

    time.sleep(3)

    return {"message": "Blocking async completed"}


@app.get("/demo/sync")
def sync_endpoint():

    time.sleep(3)

    return {"message": "Sync completed"}