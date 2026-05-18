num1 = float(input("enter first number: "))
num2 = float(input("enter second number: "))

# Choose operation
print("select operations:")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")

choice = input("enter choice (1/2/3/4): ")

# Perform calculations
if choice =='1':
    print("result:", num1 + num2)

elif choice == '2':
    print("result:" , num1 - num2)
elif choice == '3':
    print("result:" , num1 * num2)
elif choice == '4':
    if num2 != 0:
        print("result:" , num1 / num2)

    else:
        print("error: Division by zero!")

else:
    print("invalid input")