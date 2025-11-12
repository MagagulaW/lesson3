def c_to_f(c):
    return (c * 9/5) + 32

def f_to_c(f):
    return (f - 32) * 5/9

try:
    choice = input("Convert (1) Celsius to Fahrenheit or (2) Fahrenheit to Celsius: ")
    temp = float(input("Enter temperature: "))

    if choice == "1":
        print(f"{temp}°C = {c_to_f(temp):.2f}°F")
    elif choice == "2":
        print(f"{temp}°F = {f_to_c(temp):.2f}°C")
    else:
        print("Invalid choice!")
except ValueError:
    print("⚠️ Please enter a valid number.")
