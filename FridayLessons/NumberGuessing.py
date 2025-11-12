import random

def guess_game():
    number = random.randint(1, 10)
    attempts = 3

    while attempts > 0:
        try:
            guess = int(input("Guess a number (1–10): "))
            if guess == number:
                print("🎉 Correct! You win!")
                break
            elif guess < number:
                print("Too low!")
            else:
                print("Too high!")
            attempts -= 1
        except ValueError:
            print("⚠️ Enter a number only.")
    else:
        print(f"😞 You lost! The number was {number}")

guess_game()
