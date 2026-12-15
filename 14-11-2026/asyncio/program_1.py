import asyncio
# ordinary function 
# def check_customer():
#     print("Checking customre")

#asynchronous function 
async def check_customer():
    print("Checking customer")

result = check_customer()

asyncio.run(result)

#scheduling the corroutine object to execute



