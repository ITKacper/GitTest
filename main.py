import random
import time

words = ["reach","blind","guess","joint","piano","claim","stake","kneel","clash","sight","plant","brain","crime","craft","Koran",
         "ready","crack","pitch","mouth","thank","beard","dozen","knock","snail","lunch","bless","ample","trace","quiet","cable"]

chosen = random.choice(words)
print("-----Wordle-----")
amount = 0
while True:
    guess = input("Guess the 5-letter word ")

    if len(guess) != 5:
        guess = input("Guess the 5-LETTER word ")
        print()
    elif guess == chosen:
        print("Correct!")
        break
    else:
        amount += 1
        for i in range(5):
            if guess[i] == chosen[i]:
                print("🟩", end=" ")
            elif guess[i] in chosen:
                print("🟨", end=" ")
            else: print("🟥", end=" ")
    if amount == 6:
        break



