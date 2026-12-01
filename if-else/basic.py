# age = int(input("Please enter your age: "))
# if age < 13:
#     print("Child")
# elif age < 18:
#     print("Teenager")
# else:
#     print("Adult")

# problem 2: 
# number = int(input("please enter a number: "))
# if number >= 0:
#     print("Positive number")
# else: 
#     print("Negative number")

# problem 3:
# marks = int(input("please enter your marks: "))
# if marks >= 90:
#     grade  = "A"
# elif marks >= 80:
#     grade = "B"
# elif marks >= 60:
#     grade = "C"
# elif marks >= 35:
#     grade = "D"
# else:
#     grade = "F"
    
# print("Grade: ", grade)

# Problem 4:
# num = float(input("Enter a number: "))
# num = int(num)
# if num % 2 == 0:
#     print("Even Number")
# else:
#     print("Odd Number")

# problem 5:
# temperature = int(input("Enter the temperature: "))
# sunny_input = input("Is it sunny? (yes/no): ").strip().lower()
# is_sunny = sunny_input == "yes"

# if temperature > 20 and is_sunny:
#     print("It's warm and sunny")
# else:
#     print("It's not warm and sunny")


#problem 6:
# num1 = int(input("Enter number 1: "))
# num2 = int(input("Enter number 2: "))

# if num1 > num2:
#     print(num1, "is greater than", num2)
# elif num2 > num1:
#     print(num2, "is greater than", num1)
# elif num1 == num2:
#     print("Both numbers are equal")
# else:
#     print("Invalid input")

# problem 7:
# number = int(input("Enter a number: "))
# if number % 5 == 0:
#     print(number,"is completely divisible by 5")
# else:
#     print(number, "is not divisible")

# problem 8:
# number = 10
# second_number = 10
# first_array = []
# second_array = []

# if number > 15:
#     print("1")

# if first_array:
#     print("2")

# if len(second_array) == 2:
#     print("3")

# if len(first_array) + len(second_array) == 5:
#     print("4")

# if first_array and first_array[0] == 1:
#     print("5")

# if not second_number:
#     print("6")

# problem 9: 
# num1 = int(input("Enter number 1 : "))  # 20
# num2 = int(input("Enter number 2 : "))  # 10
# num3 = int(input("Enter number 3 : "))  # 5 

# if num1 == num2 == num3:
#     print("All three numbers are equal")

# elif num1 == num2 and num1 > num3:
#     print(num1, "and", num2, "are equal and greatest")

# elif num2 == num3 and num2 > num1:
#     print(num2, "and", num3, "are equal and greatest")

# elif num1 == num3 and num1 > num2:
#     print(num1, "and", num3, "are equal and greatest")

# elif num1 > num2 and num1 > num3:
#     print(num1, "is the greatest number")

# elif num2 > num1 and num2 > num3:
#     print(num2, "is the greatest number")

# else:
#     print(num3, "is the greatest number")

# problem 10
# age = 22
# is_student = False
# has_discount_code = True
# if(age < 18 or age > 65) and not is_student or has_discount_code: 
#     print("Discount applies")

# problem 11
# temperature = 25
# is_raining = False
# is_weekend = True

# if (temperature > 20 and not is_raining) or is_weekend:
#   print("Great day for outdoor activities!")

# problem 12
# username = "usaid"
# password = "secret@123"
# is_verified = False

# if username or password and is_verified:
#     print("Login successful")
# else:
#     print("Login failed")

# problem 13
# Inside the editor, complete the following steps:
# 1.Create a variable age with the value 20
# 2.Write an if statement that prints "Child" if age is less than 13
# 3.Add an elif that prints "Teenager" if age is less than 18
# 4.Add an else that prints "Adult"

age = int(input("Enter age : "))

if age < 13:
	print("Child")
elif age < 18:
	print("Teenager")
else:
	print("Adult")