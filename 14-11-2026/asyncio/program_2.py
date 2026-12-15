import asyncio
# ordinary function 
# def check_customer():
#     print("Checking customre")

#asynchronous function 
async def check_customer(var_v):
    print("Checking customer", var_v)


#scheduling the corroutine object to execute

async def main():
    await check_customer(1)
    await check_customer(2)
    await check_customer(3)


asyncio.run(main()) # entry point 

