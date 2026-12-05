import asyncio
import httpx


async def get_post(post_id):

    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"

    async with httpx.AsyncClient() as client:

        response = await client.get(url)

        response.raise_for_status()

        return response.json()


async def main():

    post = await get_post(1)         

    print(post)
    print(post['userId'])
    print(type(post))


asyncio.run(main())