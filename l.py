class a:
    def __init__(self, name, marks):
        self.name = name          # public data
        self.__marks = marks      # private data
    def show_marks(self):
        print("Marks:", self.__marks)
s1 = a("ABC", 85)
print("Name:", s1.name)
s1.show_marks()
