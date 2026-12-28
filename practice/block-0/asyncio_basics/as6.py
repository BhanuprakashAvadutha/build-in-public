# import asyncio

# async def cook(name):
#     print(name, "started")
#     await asyncio.sleep(2)
#     print(name, "done")

# async def main():
#     jobs = []
#     for name in ["tea", "rice", "eggs"]:
#         jobs.append(cook(name))
#     await asyncio.gather(*jobs)

# asyncio.run(main())


import asyncio

async def prepare(name):
    print(f"{name} is preparing")
    await asyncio.sleep(3)
    print(f"{name} is done")


async def main():
    pro = []
    for name in ["brocali", "tea", "broad", "chia", "brown rice", "maggie"]:
        pro.append(prepare(name))
    await asyncio.gather(*pro)


asyncio.run(main())