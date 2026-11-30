# * Global Scope
age =  25;

def display():
    # todo : trying to modify the global variable without global keyword
    age = 26
    print(age)

display()

print(age)