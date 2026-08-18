'''units = int (input("Enter Electricity units:"))
if (units <= 100):
    bill = units * 5
elif units <= 200:
    bill = (100 * 5) + (units - 100) * 7
else:
    bill = (100 * 5) + (100 * 7) + (units - 200) * 10
print ("Electricity bill = ", bill)    '''


#simple interest

'''p = float(input("Enter the principal: "))
r = float(input("Enter rate of interest: "))
t = float(input("Enter time in years: "))
si = (p * r * t) / 100
A = p + si
print("simple interest is:", si)
print("total amount =",A)'''

#Age fpr vote

'''age = int(input("Enter your age : "))
if age >= 18 :
    print("You are elegible for vote.")
else:
    print("You are note elegible for vote.")'''
    
    #highest and lowest valu 

'''
a = int(input("Enter first number : "))
b = int(input("Enter second number : "))
c = int(input("enter third number : "))
if (a > b and b > c):
    print("highest value is : ", a)
    if b > c:
        print("lowest value is : ", c)
    else:
        print("lowesr value is : ", b)
        
elif (b > c):
    print("highest value is :", b)
    if a > c:
        print("lowest value is : ", c)
    else:
        print("lowest value is : ", a)
        
else:
    print("highest value is : ", c)
    if a > b:
        print("lowesst value is : ", b)
    else:
        print("lowest value is : ", a)'''
        
#square and cub valu
        
'''def abc(a):
    b = a ** 2
    c = a ** 3
    print("squar valu is : ", b)
    print("cube value is : ", c)
a = int(input("Enter value : "))
abc(a)'''

#class

'''class student:
    pass
s1=student()
print("type of student class : ", type(student))
print("type of s1 object :",type(s1))
print("Is student a data type?", isinstance(student,type))'''


'''class Student:
    def __init__(self, name, marks):
        self.name = name          # public data
        self.__marks = marks      # private data
    def show_marks(self):
        print("Marks:", self.__marks)
s1 = Student("Rahim", 85)
print("Name:", s1.name)
s1.show_marks()'''


'''my_list = [10, 20, 30, 40]
print("orginal list : ", my_list)
print("First elemments : ", my_list[0])
my_list[1] = 25
print("After modification : ",my_list)
my_list.append(50)
print("After adding element : ",my_list)


print("\n_ _ _ _ TUPLE EXECUTION _ _ _ _")

my_tuple = [10, 20, 30, 40]
print("orginal tuple : ", my_tuple)
print("Firsts element : ", my_tuple[0])'''
print(''")