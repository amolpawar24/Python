# * This is the outer function
def outer():
    name = "Amol"

    '''
        This is the inner function
    '''
    def inner():
        print(name)

    inner()

outer()