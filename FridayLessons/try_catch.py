try: # try the blocks of code below 
    num = int(input("Enter a number: ")) # accepts int as input
    print("The square is:", num ** 2) # take the user input to the exponent 2 
except ValueError: # exception and error handling
    print("⚠️ Please enter a valid number!")
