#W.A.P in Python to prove that a class is a data type.


# Define a class
class Student:
    pass

# Create an object of the class
s1 = Student()

# Print the type of the class
print("Type of Student class:", type(Student))

# Print the type of the object
print("Type of s1 object:", type(s1))

# Check whether class is a data type
print("Is Student a data type?", isinstance(Student, type))