import random

words=["python", "apple", "house", "tiger", "robot"]
word=random.choice(words)
guessed=[]
wrong=0

print("Welcome to Hangman")

while wrong<6:
    display=""
    for letter in word:
        if letter in guessed:
            display+=letter+" "
        else:
            display+="_ "
    print("\nWord:", display)
    print("Chances left:", 6-wrong)
    guess=input("Enter a letter: ").lower()
    if len(guess)!=1 or not guess.isalpha():
        print("Enter only one letter")
        continue
    if guess in guessed:
        print("Already guessed")
        continue
    guessed.append(guess)
    if guess in word:
        print("Correct")
    else:
        print("Wrong")
        wrong+=1
    win=True
    for letter in word:
        if letter not in guessed:
            win = False
            break
    if win:
        print("\nYou won! The word was", word)
        break
if wrong==6:
    print("\nYou lost! The word was", word)
    
