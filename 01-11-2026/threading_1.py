import time

def read_custommer():
    print("Reading customer record...")
    time.sleep(2)
    print("Customer record received")

def fetch_weather():
    print("Fetching weather...")
    time.sleep(3)
    print("Weather received")

def run_prediction():
    print("Running AI prediciton...")
    time.sleep(2)
    print("Prediction completed")


start= time.perf_counter()

read_custommer()
fetch_weather()
run_prediction()

end = time.perf_counter()
print("time", end- start)

