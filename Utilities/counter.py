import os


COUNTER_FILE = "counter.txt"

def get_next_counter():
    if os.path.exists(COUNTER_FILE):
        with open(COUNTER_FILE, "r") as file:
            counter = int(file.read().strip())
    else:
        counter = 1111
    counter += 1
    with open(COUNTER_FILE, "w") as file:
        file.write(str(counter))
    return counter
