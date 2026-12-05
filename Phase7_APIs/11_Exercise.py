# Exercise 3 — Asynchronous API calls

# Using httpx and asyncio:
# 1. Create an asynchronous function called get_post().
# 2. Accept an HTTP client and a post ID.
# 3. Fetch the corresponding post.
# 4. Return the JSON response.
# 5. In main(), fetch posts with IDs 1, 2 and 3 concurrently using asyncio.gather().
# 6. Print their titles.
# Hint: Use one shared httpx.AsyncClient inside an async with block.

import httpx, asyncio

async def get_post(client, post_id):
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
    response = await client.get(url)
    response.raise_for_status()
    # data = response.json()
    # print(data['title'])
    return response.json()


async def main():

    async with httpx.AsyncClient() as client:
        results = await asyncio.gather(
            get_post(client,1),
            get_post(client,2),
            get_post(client,3)
            )
    
    # print(result)

    for post in results:
        print(post["title"])

asyncio.run(main())
