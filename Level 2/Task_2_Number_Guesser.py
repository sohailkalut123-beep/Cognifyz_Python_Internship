import random
print("=" * 45)
print("         NUMBER GUESSER")
print("=" * 45)
while True:
    lower = int(input("Enter the minimum number: "))
    upper = int(input("Enter the maximum number: "))
    if lower >= upper:
        print("❌ Invalid Range! Minimum should be less than Maximum.\n")
        continue
    secret_number = random.randint(lower, upper)
    max_attempts = 10
    attempts = 0
    print(f"\nGuess the number between {lower} and {upper}")
    print(f"You have {max_attempts} attempts.\n")

    while attempts < max_attempts:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1
            if guess < secret_number:
                print(f"📉 Too Low! Attempts Left: {max_attempts - attempts}\n")
            elif guess > secret_number:
                print(f"📈 Too High! Attempts Left: {max_attempts - attempts}\n")
            else:
                print("\n🎉 Congratulations!")
                print(f"You guessed the correct number: {secret_number}")
                print(f"Attempts Used: {attempts}")
                break
        except ValueError:
            print("❌ Please enter a valid number.\n")
    else:
        print("\n💀 Game Over!")
        print(f"The correct number was: {secret_number}")
    choice = input("\nDo you want to play again? (Y/N): ").lower()
    if choice != "y":
        print("\nThanks for playing! 👋")
        break