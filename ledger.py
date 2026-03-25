# ledger.py

def ledger(a, b):
    total = a + b
    difference = a - b
    
    print("Total:", total)
    print("Difference:", difference)

# Input
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

ledger(num1, num2)