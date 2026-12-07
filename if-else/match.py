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

day = 4
match day:
  case 6:
    print("Today is Saturday")
  case 7:
    print("Today is Sunday")
  case _:
    print("Looking forward to the Weekend")