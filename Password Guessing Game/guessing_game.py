import random

easy_words = ["apple", "train", "tiger", "money", "india", "banana"]
medium_words = ["python", "monkey", "earth", "laptop", "bottle", "planet", "dog", "cat"]
hard_words = ["elephant", "computer", "notebook", "umbrella", "dimond", "mountain", "water", "sky"]

print("****Welcome to the Password Guessing game****")
print("Enter difficulty Level. eg(easy, medium or hard)")

level = input("Enter difficulty:").lower()

if level == "easy":
    secret = random.choice(easy_words)
elif level == "medium":
    secret = random.choice(medium_words)
elif level == "hard":
    secret = random.choice(hard_words)
else:
    print("Invalid choice! Defaulting to easy level.")
    secret = random.choice(easy_words)

attempts = 0
print("Guess the secret password.")

while True:
    guess = input("Enter your guees: ").lower()
    attempts += 1

    if guess == secret:
        print(f'Congratulations you gussed it in {attempts} attempts.')
        break

    hint = ""

    for i in range(len(secret)):
        if i < len(guess) and guess[i] == secret[i]:
            hint += guess[i]
        else:
            hint += "_"

    print("Hint: ",hint)
print("Game Over.")



          






