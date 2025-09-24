import asyncio
import time

async def main(arg1, arg2):
    task = asyncio.create_task(get_sum(arg1, arg2))
    task2 = asyncio.create_task(get_difference(arg1, arg2))
    result = await task
    result2 = await task2
    print(result, result2)
async def get_sum(arg1, arg2):
    print('sum')
    await asyncio.sleep(3)
    return arg1 + arg2
async def get_difference(arg1, arg2):
    print('difference')
    await asyncio.sleep(1)
    return arg1 - arg2

print(time.strftime('%X'))
asyncio.run(main(6,7))
print(time.strftime('%X'))