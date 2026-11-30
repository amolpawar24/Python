# * Outer Function

def outer():

    name = "Amol"

    # Nested Level 1 Function
    def middle():
        age = 25

        # Nested Level 2 function
        def inner() :
            print(name);
            print(age);

        inner();

    middle();

outer();