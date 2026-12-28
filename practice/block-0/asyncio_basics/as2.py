import asyncio

async def tea():
    print("the milk is boiling")
    await asyncio.sleep(8)
    print("the tea is done")

async def biryani():
    print("all ingrrdeints are gathering")
    await asyncio.sleep(4)
    print("the biryani is done")

async def main():
    await asyncio.gather(biryani(), tea())


asyncio.run(main())