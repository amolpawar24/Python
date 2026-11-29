# --------------------------------
# Student Information Program
# --------------------------------

# Declaring student information
name = "Amol"
age = 25
marks = 85

# Checking student result
if marks >= 40:

    # Displaying pass message
    result = "Pass"

else:

    # Displaying fail message
    result = "Fail"


# Function to display student details
def display_student():

    """
    This function displays
    student information.
    """

    print("Student Name:", name)
    print("Student Age:", age)
    print("Student Marks:", marks)
    print("Student Result:", result)


# Calling the function
display_student()