def calculator():
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        operation = input("Enter operation (+, -, *, /): ")

        if operation == "+":
            print("Result:", num1 + num2)
        elif operation == "-":
            print("Result:", num1 - num2)
        elif operation == "*":
            print("Result:", num1 * num2)
        elif operation == "/":
            print("Result:", num1 / num2)
        else:
            print("Invalid operation!")
    except ValueError:
        print("⚠️ Please enter numbers only!")
    except ZeroDivisionError:
        print("⚠️ Cannot divide by zero!")

calculator()
