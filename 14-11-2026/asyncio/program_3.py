import asyncio


async def check_customer(var_v):
    print("Checking customer", var_v)
    await asyncio.sleep(2) #blocking
    print("Customer check completed", var_v)

async def main():
    await check_customer(1)
    await check_customer(2)


#asyncio.run(main()) #entry point
asyncio.run(main())

#await can be done for functions that are asynchronous
#as soon as await is encountered, event loop will run the function that is ready to run

# await is still sequential
# code is asynchronous code but function calls are still one after other