def convert_currency(amount, rate):
    return amount * rate

try:
    print("Currency Converter")
    print("1. USD to ZAR")
    print("2. ZAR to USD")

    choice = input("Choose option: ")
    amount = float(input("Enter amount: "))

    if choice == "1":
        print(f"${amount} = R{convert_currency(amount, 18.75):.2f}")
    elif choice == "2":
        print(f"R{amount} = ${convert_currency(amount, 1/18.75):.2f}")
    else:
        print("Invalid choice.")
except ValueError:
    print("⚠️ Please enter a valid amount.")
