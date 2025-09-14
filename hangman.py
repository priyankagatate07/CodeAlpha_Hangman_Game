import random

words = ["apple", "banana", "cherry", "date", "elderberry"]

word = random.choice(words)

guessed = []

incorrect = 0

max_incorrect = 6

display = ["_"] * len(word)

while incorrect < max_incorrect and "_" in display:
    print(" ".join(display))
    guess = input("Guess a letter: ").lower()
    if guess in guessed:
        print("Already guessed")
        continue
    guessed.append(guess)
    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                display[i] = guess
    else:
        incorrect += 1
        print(f"Incorrect guesses: {incorrect}")

if "_" not in display:
    print("You win! Word was:", word)
else:
    print("You lose! Word was:", word)