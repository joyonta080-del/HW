#.W.A.P to demonstrate private data encapsulation in a class

class Student:
    def __init__(self, name, marks):
        self.name = name          # public data
        self.__marks = marks      # private data
    def show_marks(self):
        print("Marks:", self.__marks)
s1 = Student("Rahim", 85)
print("Name:", s1.name)
s1.show_marks()
