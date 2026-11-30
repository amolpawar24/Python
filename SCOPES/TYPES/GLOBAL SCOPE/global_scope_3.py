# todo:- Initially, we create a global variable age with the value 25.
# todo:- Inside the display() function, we assign 30 to age.
# todo:- Python treats age inside the function as a new local variable.
# todo:- Therefore, the global variable remains unchanged.
# todo:- The local variable stores 30, whereas the global variable still stores 25.

# ? :-When we assign a value to a variable inside a function, Python considers that variable local by default.
# ? :-If we want to reassign a variable belonging to an outer scope, we need to tell Python which variable we want to modify.
age = 25

def display():
    age = 30
    print("Inside Function:", age)

display()

print("Outside Function:", age)