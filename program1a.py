num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

print("\nChoose  operation: ")
print("1 - Add")
print("2 - Subtract")
print("3 - Multipy")
print("4 - Divide")

choice = int(input("Enter your choice(1 - 4): "))

if choice == 1:
    print("Result: ", num1 + num2)
elif choice == 2:
    print("Result: ", num1 - num2)
elif choice == 3:
    print("Result: ", num1 * num2)
elif choice == 4:
    if num2 != 0:
        print("Result: ", num1 / num2)
    else:
        print("Error: Division by zero is not allowed.")
else:
    print("Invalid Choice.")