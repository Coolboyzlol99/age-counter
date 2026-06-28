#Starting print
print("In this program I have made a age counter.")

try:
    age = int(input("Enter your age: "))

    if age < 0:
        raise ValueError

    if age % 2 == 0:
        print("The age is even.")
    else:
        print("The age is odd.")

except ValueError:
    print("Please enter a valid age.")