# 2. A main() that calls ravi, sita and john together.

# 3. The start button at the bottom.

# You should get:

import asyncio

async def call(friend):
    print(f"{friend} ringing")
    await asyncio.sleep(2)
    print(f"{friend} answered")


async def main():
    await asyncio.gather(call("ravi"),call("sita"),call("john"))


asyncio.run(main())
