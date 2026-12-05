import asyncio

async def task(name,seconds):
    print(f"{name} started")
    await asyncio.sleep(seconds)
    print(f"{name} finished")
    return name

async def main():
    result = await asyncio.gather(
        task("Task A",3),
        task("Task B",2),
        task("Task C",2)
    )
    print(result)

asyncio.run(main())