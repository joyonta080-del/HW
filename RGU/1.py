#.Write a program (W.A.P) in Python to calculate the electricity bill based on the 
# following conditions:0-100:5 rs 101-200:7 rs Above 200:10 rs
units = int(input("Enter electricity units: "))
if (units <= 100):
    bill = units * 5
elif units <= 200:
    bill = (100 * 5) + (units - 100) *7
else:
    bill = (100 * 5) + (100 * 7) + (units - 200) * 10
print("electricity bill = ", bill)
