# ranker.py

def rank_numbers(a, b):
    if a > b:
        print("First number is greater")
    elif b > a:
        print("Second number is greater")
    else:
        print("Both numbers are equal")

# Input
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

rank_numbers(num1, num2)