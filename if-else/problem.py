#Q1. Divisible by 2 and 5
num = int(input("Enter number : "))

if num % 2 == 0 and num % 5 == 0:
    print("Divisible by both")
elif num % 2 == 0:
    print("Divisible by 2")
elif num % 5 == 0:
    print("Divisible by 5")
else:
    print("Not divisible by both")