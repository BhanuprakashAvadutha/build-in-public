# import asyncio
# import httpx

# async def ask(user_id):
#     async with httpx.AsyncClient() as client:
#         r = await client.get(f"https://jsonplaceholder.typicode.com/users/{user_id}")
#         print(user_id, r.status_code)

# async def main():
#     await asyncio.gather(ask(1), ask(2), ask(3))

# asyncio.run(main())


import asyncio
import httpx

async def ask(user_id):
    async with httpx.AsyncClient() as client:
        r = await client.get(f"https://jsonplaceholder.typicode.com/users/{user_id}")
        print(user_id, r.status_code)


async def main():
    for i in range(12, 1):
        await asyncio.gather(ask(i))

asyncio.run(main())

