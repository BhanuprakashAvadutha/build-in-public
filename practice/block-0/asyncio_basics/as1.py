import asyncio

async def make_tea():
    print("tea started")
    await asyncio.sleep(2)
    print("tea ready")

asyncio.run(make_tea())

import asyncio 

async def create_foam():
    print("skimming milk")
    await asyncio.sleep(1)
    print("foam ready")


asyncio.run(create_foam())