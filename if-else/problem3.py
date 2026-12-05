units = int(input("Enter Electricity units : "))

if units == 0:
   bill = 0

elif units < 0:
    bill = "Invalid Input"

elif units > 0 and units <= 100:
    bill = units * 5

elif units <= 200:
    bill = (100 * 5) + (units - 100) * 7

elif units > 200:
    bill = (100 * 5) + (100 * 7) + (units - 200) * 10

else:
    bill = 0

print("Total Electricity Bill: ₹", bill)