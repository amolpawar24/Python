# * Declaring the global variable

age = 25;

def display():
    global age
    age = 26;
    print(age)

display();

# * Trying to accessing thr global variable
print(age)