from concurrent.futures import ThreadPoolExecutor
import time


def check_service(service_name):
    print(f"Checking {service_name}...")
    time.sleep(2) 
    return f"{service_name}: healthy"

services = ["Customer API","Payment API", "Inventory API"," Weather API" , "Notification API"]


with ThreadPoolExecutor(max_workers=3) as executor:
    future  = executor.submit(check_service, "Customer API")

    print("The job has been submitted")
    print("Is it finished?" , future.done())

    result = future.result()

    print("Result: " , result)
 

print("All checks complete")
