def calculator(a, b, operation):
    if operation == "1":
        def addition(a, b):
            return a + b
        print(addition(num_1, num_2))   
    elif operation == "2":
        def Subtraction(a, b):
            return a - b
        print(Subtraction(num_1, num_2))
    elif operation == "3":
        def Multiplication(a, b):
            return a * b
        print(Multiplication(num_1, num_2))
    elif operation == "4":
        if b != 0:
            def Division(a, b):
                return a / b
            print(Division(num_1, num_2))
        else:
            print("Error: Division by zero is not allowed.")
    else:
        print("Error: Invalid operator.")
num_1 = float(input("Enter the first number: "))
num_2 = float(input("Enter the second number: "))
print("\n SELECT AN OPERATION: ")
print("Enter 1 for Addition")
print("Enter 2 for Subtraction")
print("Enter 3 for Multiplication")
print("Enter 4 for Division")
operation = input("Enter the operator (1, 2, 3, 4): ")
calculator(num_1, num_2, operation)

