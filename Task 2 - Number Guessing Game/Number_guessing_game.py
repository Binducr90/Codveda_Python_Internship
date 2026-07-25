import random

# Generate a random number between 1 and 100
secret_number = random.randint(1, 100)

# Maximum number of attempts
max_attempts = 7

print("===== Number Guessing Game =====")
print("I have selected a number between 1 and 100.")
print(f"You have {max_attempts} attempts to guess it.\n")

for attempt in range(1, max_attempts + 1):

    while True:
        guess = input(f"Attempt {attempt}: Enter your guess (1-100): ")

        # Check if the input is a number
        if not guess.isdigit():
            print("❌ Please enter numbers only!")
            continue

        guess = int(guess)

        # Check if the number is within range
        if guess < 1 or guess > 100:
            print("❌ Please enter a number between 1 and 100.")
            continue

        break

    if guess == secret_number:
        print("🎉 Congratulations! You guessed the correct number.")
        break
    elif guess < secret_number:
        print("📉 Too Low! Try again.\n")
    else:
        print("📈 Too High! Try again.\n")

else:
    print(f"❌ Game Over! The correct number was {secret_number}.")