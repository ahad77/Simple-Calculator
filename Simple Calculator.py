num_1= float(input("Enter the number: "))
num_2= float(input("Enter the number: "))
operation= float(input("Enter the operation (+, -, *, /, %, //, **): "))

if operation == '+':
    print(f'Addition: {num_1 + num_2}')

elif operation == '-':
    print(f'Subtraction: {num_1 - num_2}')

elif operation == '*':
    print(f'Multiplication: {num_1 * num_2}')

elif operation == '/':
    if num_2 != 0:
        print(f'Division: {num_1 / num_2}')
    else:
        print("Error: Division by zero is not allowed.")

elif operation == '%':
    if num_2 != 0:
        print(f'Modulus: {num_1 % num_2}')
    else:
        print("Error: Division by zero is not allowed.")

elif operation == '//':
    if num_2 != 0:
        print(f'Floor Division: {num_1 // num_2}')
    else:
        print("Error: Division by zero is not allowed.")

elif operation == '**':
    print(f'Exponentiation: {num_1 ** num_2}')

else:
    print("Invalid operation. Please enter a valid operation.")

