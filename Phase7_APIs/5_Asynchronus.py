# async def get_data():
#     response = await client.get(url)
#     data = response.json()

#     return data

import asyncio
# import time

async def greet():
    await asyncio.sleep(2)       #Does not block the tread just waits for 2 sec
    # time.sleep(2)
    return "Hello Tejas"         #Executes immediately 


async def main():
    result = await greet()

    print(result)


asyncio.run(main())