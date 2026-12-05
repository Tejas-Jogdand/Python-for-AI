import time

def task(name, seconds):
    print(f"{name} started")

    time.sleep(seconds)              #blocks the tread completely 

    print(f"{name} completed")


task("API A", 3)
task("API B", 2)
task("API C", 4)