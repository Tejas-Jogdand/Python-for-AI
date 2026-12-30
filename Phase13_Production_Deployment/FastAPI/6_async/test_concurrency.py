import asyncio
import time
import httpx

BASE_URL = "http://127.0.0.1:8000"


async def test_endpoint(path):

    async with httpx.AsyncClient(timeout=15.0) as client:

        start = time.perf_counter()

        responses = await asyncio.gather(
            client.get(f"{BASE_URL}/demo/{path}"),
            client.get(f"{BASE_URL}/demo/{path}")
        )

        elapsed = time.perf_counter() - start

        print(f"\nEndpoint: {path}")
        print(f"Elapsed: {elapsed:.2f} seconds")

        for response in responses:
            print(response.json())


async def main():

    await test_endpoint("async")
    await test_endpoint("blocking-async")
    await test_endpoint("sync")


asyncio.run(main())