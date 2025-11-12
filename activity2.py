# Define a function to check voting eligibility
def check_voting_eligibility():
    # Ask for user details
    name = input("Enter your name: ")
    age = int(input("Enter your age: "))

    # Decision making: check if the user is old enough to vote
    if age >= 18:
        print(f"\n{name}, you are eligible to vote! ✅")
    else:
        print(f"\nSorry {name}, you are not eligible to vote yet. ❌")

    # Print the user's name three times using a loop
    print("\nYour name printed three times:")
    for i in range(3):
        print(name)

# Call (run) the function
check_voting_eligibility()
