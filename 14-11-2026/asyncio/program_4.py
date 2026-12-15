import asyncio
import time

async def check_customer(var_v):
    print("Checking customer", var_v)
    await asyncio.sleep(2) #blocking
    print("Customer check completed", var_v)

async def main():
   
    
    start = time.perf_counter()

    # await check_customer(1)
    # await check_customer(2)

    #creates and schedule
    customer_task_1 = asyncio.create_task(check_customer(1))
    customer_task_2 = asyncio.create_task(check_customer(2))

    await customer_task_1
    await customer_task_2


    print(f"Elapsed: {time.perf_counter() - start:.2f} seconds")

#asyncio.run(main()) #entry point
asyncio.run(main())

#await can be done for functions that are asynchronous
#as soon as await is encountered, event loop will run the function that is ready to run

# await is still sequential
# code is asynchronous code but function calls are still one after other