# * Outer Function

def outer():
    city = "Pune";

    # * This is inner function
    def inner():
        nonlocal city;
        
        city = "Pandharpur"

    inner()

    print(city)

outer();