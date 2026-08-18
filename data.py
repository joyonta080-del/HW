class Student:
    def _init_(self, name, marks):
        self.name = name          # public data
        self.__marks = marks      # private data
    def show_marks(self):
        print("Marks:", self.__marks)
# object create
s1 = Student("Rahim", 85)
# accessing public data
print("Name:", s1.name)
# accessing private data using method
s1.show_marks()
# direct access to private data (will cause error)
# print(s1.__marks)