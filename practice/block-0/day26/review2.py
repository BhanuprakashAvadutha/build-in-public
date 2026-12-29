# async function download(name): it prints that it started, 
# waits 2 seconds, and prints that it's done. Its first line is:

# async def download(name: ____):

import asyncio

async def download(name: str):
    print(name, "started")
    await asyncio.sleep(2)
    print("done")

# Write main(): loop over ["photo", "song", "movie"], 
# put each job in a basket, and start them all together after the loop.

async def main():
    jobs = []
    for name in ["photo", "song", "movie"]:
        jobs.append(download(name))
    await asyncio.gather(*jobs)

asyncio.run(main())


