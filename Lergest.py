#Write a program to calculate largest number among 5 number

# ৫টি সংখ্যা ইনপুট নেওয়া
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
num3 = float(input("Enter third number: "))
num4 = float(input("Enter fourth number: "))
num5 = float(input("Enter fifth number: "))

# max() ফাংশন ব্যবহার করে সবচেয়ে বড় সংখ্যা বের করা
largest = max(num1, num2, num3, num4, num5)

print("The largest number is:", largest)