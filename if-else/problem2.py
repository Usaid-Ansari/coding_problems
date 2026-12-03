user = int(input("Enter Amount : "))

if user > 5000:
    print("20% discount")
elif user > 3000:
    print("10% discount")
else:
    print("No discount")