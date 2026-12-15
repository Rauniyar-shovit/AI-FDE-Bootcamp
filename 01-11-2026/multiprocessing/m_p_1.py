import multiprocessing
import time

def process_job():
    print("child process: job started")
    time.sleep()
    print("child process: job completed")



if(__name__ == "__main__"):
    process = multiprocessing.Process(target= process_job)

    process.start()

    print("Main process: I can countinue working")

    process.join()

    print("Main process: child has finished")

