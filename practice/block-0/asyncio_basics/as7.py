import asyncio
import time
import httpx

async def ask(client, user_id):
    r = await client.get(f"https://jsonplaceholder.typicode.com/users/{user_id}")
    print(user_id, r.status_code)

async def main():
    async with httpx.AsyncClient() as client:
        jobs = []
        for i in range(1, 21):
            jobs.append(ask(client, i))
        await asyncio.gather(*jobs)
        # 1. an empty basket: jobs
        # 2. a loop: i goes from 1 to 20
        # 3.     put ask(client, i) in the basket
        # 4. after the loop: gather all the jobs

start = time.time()
asyncio.run(main())
print("seconds:", round(time.time() - start, 1))