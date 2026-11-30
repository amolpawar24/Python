# * Global Variable

count = 0;

def increment():
    global count # * Trying to modify the global keyword
    count = count + 1;

def display():
    print(count)

increment()
increment()
increment()

display()