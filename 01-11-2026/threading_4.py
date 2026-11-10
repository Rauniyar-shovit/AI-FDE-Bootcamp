# threading.lock()

import time, threading

counter = 0
counter_lock = threading.Lock()

def increment():
    global counter

    for _ in range(1000):
        with counter_lock:
            current = counter
            time.sleep(0)
            counter = current+ 1


threads = [ threading.Thread(target=increment),
           threading.Thread(target=increment)]


for thread in threads:
    thread.start()


for thread in threads:
    thread.join()


print("Expected:" ,2000)
print("Actual" , counter)

#  if two threads read. the same old value before either writes the updated value 
# one increment can be lost. This is called a race condition 

