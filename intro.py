# Simple input and variable example
name = input("Enter your name: ")
age = int(input("Enter your age: "))

if age >= 18:
    print(f"Hello {name}, you are {age} years old and You are eligible to vote.")
else:
    print(f"Hello {name}, you are {age} years old and You are too young to vote.")

