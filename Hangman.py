import random
animals = ["dog", "cat", "lion", "pig", "deer"]
word = random.choice(animals)
guessed = []
wrong = 0
max_wrong = 6
print("Welcome to HANGMAN game...")
print("Topic: Animals")
display = ["_"] * len(word)
print(" ".join(display))
while wrong < max_wrong:
    letter = input("Enter a letter: ")
    if letter.lower() in guessed:
        print("Already guessed!")
        continue
    guessed.append(letter)
    if letter in word:
        for i in range(len(word)):
            if word[i] == letter:
                display[i] = letter
        print(" ".join(display))
    else:
        wrong += 1
        print("Wrong guess! Chances left:", max_wrong - wrong)

    if "_" not in display:
        print("You got it! The word is", word.upper())
        break
if wrong == max_wrong:
    print("Your chance is over!! The word was", word.upper())
