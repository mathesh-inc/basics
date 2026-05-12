x = int(input("Enter the first number: "))
y = int(input("Enter the second number: "))
z = int(input("Enter the third number: "))
if x > y and x > z:
    print("The greatest number is:", x)
elif y > z:
    print("The greatest number is:", y)
else:
    print("The greatest number is:", z) 