num = int(input("Enter a number: "))

if num > 50:
    print("The number is greater than 50.")
    if num%2 == 0:
        print("The number is also even.")
    else:
        print("The number is also odd.")
else:
    print("Number is less than 50.")