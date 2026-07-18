import random
print("=" * 40)
print("      NUMBER GUESSING GAME")
print("=" * 40)

secret_number = random.randint(1, 100)
attempts = 0

while True:
    try:
        guess = int(input("Guess a number (1-100): "))
        attempts += 1
        if guess < secret_number:
            print("📉 Too Low! Try Again.\n")
        elif guess > secret_number:
            print("📈 Too High! Try Again.\n")
        else:
            print("\n🎉 Congratulations!")
            print(f"You guessed the correct number: {secret_number}")
            print(f"Total Attempts: {attempts}")
            break
    except ValueError:
        print("❌ Please enter a valid number.\n")