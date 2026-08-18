#Write a program to calculate to electricity bill 1 to 100=5rs  101 to 150=7rs 151=10

# Electricity Bill Calculation
units = int(input("Enter units: "))

if units <= 100:
    bill = units * 5
elif units <= 150:
    bill = (100 * 5) + ((units - 100) * 7)
else:
    bill = (100 * 5) + (50 * 7) + ((units - 150) * 10)

print("Total Electricity Bill: ", bill)