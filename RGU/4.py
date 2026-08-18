#WAP to calculate simple interest

P = float(input("Enter Principal: ")) 
R = float(input("Enter Rate of Interest: ")) 
T = float(input("Enter Time in years: ")) 

SI = (P * R * T) / 100

print("The Simple Interest is:", SI)