# Instead of writing many if..else statements, you can use the match statement.
# The match statement selects one of many code blocks to be executed.
# The match statement is similar to the switch statement in other languages.

# day = int(input("Enter a day Number : "))
# match day:
#   case 1:
#     print("Monday")
#   case 2:
#     print("Tuesday")
#   case 3:
#     print("Wednesday")
#   case 4:
#     print("Thursday")
#   case 5:
#     print("Friday")
#   case 6:
#     print("Saturday")
#   case 7:
#     print("Sunday")

# Default Value

# day = 4
# match day:
#   case 6:
#     print("Today is Saturday")
#   case 7:
#     print("Today is Sunday")
#   case _:
#     print("Looking forward to the Weekend")

# Combine Value
# day = int(input("Enter day : "))
# match day:
#     case 1 | 2 | 3 | 4 | 5:
#         print("Today is Weekday")
#     case 6 | 7:
#         print("I Love weekends!..")
#     case _:
#         print("Invalid Input")

# Challenge
# Instructions
# Inside the editor, complete the following steps:
# 1.Create a variable day with the value 3
# 2.Use a match statement to check the value of day
# 3.Add a case 3 that prints "Wednesday"
# 4.Add a wildcard case _ that prints "Other day"

day = 3
match day:
	case 3:
		print("Wednesday")
	case _:
		print("Other day")