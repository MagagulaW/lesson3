try:
    num = int(input("Enter a number: "))
    print(f"The square of {num} is {num**2}")
except ValueError:
    print("⚠️ That’s not a number! Please enter digits only.")
finally:
    print("Program complete.")
