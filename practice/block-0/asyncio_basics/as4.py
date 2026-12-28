# import asyncio

# async def cook(name, seconds):
#     print(name, "started")
#     await asyncio.sleep(seconds)
#     print(name, "done")

# async def main():
#     await asyncio.gather(cook("tea", 2), cook("rice", 5), cook("coffie", 3))

# asyncio.run(main())

import asyncio

async def prepare(str):
    print(f"{str} is preparing")
    await asyncio.sleep(2)
    print(f"{str} is all done")

async def cook(str):
    print(f"{str} is completed check you can start")
    await asyncio.sleep(3)
    print(f"{str}is done you are have {str}")

async def main():
    await asyncio.gather(prepare("chicken"), prepare("fry"))
    await asyncio.gather(cook("chicken"), cook("fry"))
    

asyncio.run(main())