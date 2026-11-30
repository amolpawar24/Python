# * Outer Function

def outer():
    age = 25;

    # * This is inner function
    def inner():
        nonlocal age # todo:-The nonlocal keyword allows the inner function to modify the enclosing variable.
        age = 26

    inner()

    print(age)

outer();