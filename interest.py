#WAP to calculate simple interest


# ইউজার থেকে ইনপুট নেওয়া
P = float(input("Enter Principal: ")) #(আসল টাকা)
R = float(input("Enter Rate of Interest: ")) #(সুদের হার)
T = float(input("Enter Time in years: ")) #(সময় বছরে)

# সরল সুদ গণনা (Simple Interest Calculation)
SI = (P * R * T) / 100

# ফলাফল প্রিন্ট করা (মনে রাখবেন, print এর পর '=' হবে না)
print("The Simple Interest is:", SI)