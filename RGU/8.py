'''s.'Write a program in Python to find the highest and 
the lowest numbers among three numbers entered by the user using conditional statement'''

a = int (input("Enter first number : "))
b = int (input("Enter second number : "))
c = int (input("Enter third number : "))
if (a > b and a > c ):
    print("The highest value is : ", a)
    if b > c:
        print("Lowest value is : ", c)
    else:
        print("Lowest value is : ", b)

elif (b > c):
    print("The highest value is : ", b)
    if a > c:
        print("Lowest value is : ", c)
    else:
        print("Lowest value is : ", a)
        
else:
    print("The highest value is : ", c)
    if a > b:
        print("Lowest value is : ", b)
    else:
        print("Lowest value is : ", a)                
        