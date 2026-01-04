import random

words = ['rainbow', 'computer', 'science', 'programming',
         'python', 'mathematics', 'player', 'condition',
         'reverse', 'water', 'board', 'geeks']
word = random.choice(words)
print(word)
letters = list(word)

print("Guess the characters.")

guess = input("Guess a character")

guesses = ''
turns = 12
while turns > 0:
    failed = 0
    for letter in letters:
        if guess == letter:
            print(letter, end=" ")
        else:
            print("_")
        failed += 1

    if failed == 0:
        print("You win")
        print("The word is: ", word)
        break

    print()
    guess = input("guess a character")

    guesses += guess
    if guess != word:
        turn -= 1
        print("Wrong")
        print("You have ", + turns, " more guesses")

        if turns == 0:
            print("You loose")