balance = 1000  # starting balance
pin = "1234"    # preset pin

attempts = 0
while attempts < 3:
    entered_pin = input("Enter your PIN: ")
    if entered_pin == pin:
        print("PIN accepted! Access granted.")
        break
    else:
        print("Incorrect PIN. Try again.")
        attempts += 1
else:
    print("Too many incorrect attempts. Card blocked.")
    exit()

while True:
    print("\n=== ATM Menu ===")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    try:
        choice = int(input("Enter your choice (1–4): "))
        
        if choice == 1:
            print(f"Your balance is R{balance}")
        
        elif choice == 2:
            amount = float(input("Enter amount to deposit: "))
            if amount > 0:
                balance += amount
                print(f"R{amount} deposited successfully. New balance: R{balance}")
            else:
                print("Invalid amount. Try again.")
        
        elif choice == 3:
            amount = float(input("Enter amount to withdraw: "))
            if amount <= balance and amount > 0:
                balance -= amount
                print(f"R{amount} withdrawn successfully. New balance: R{balance}")
            else:
                print("Insufficient funds or invalid amount.")
        
        elif choice == 4:
            print("Thank you for using our ATM. Goodbye!")
            break
        
        else:
            print("Invalid option. Please select from 1 to 4.")

    except ValueError:
        print("Error: Please enter a number, not text.")


