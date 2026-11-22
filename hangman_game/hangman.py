import random
hangman_guess=["pakistan","china","india","afghanistan","america"]
word_to_guess=random.choice(hangman_guess)
length=len(word_to_guess)
print(f"The word has {len(word_to_guess)} letters.")
guesses=0
correct_guesses = []
while(guesses < 5):
    guess=input("enter your guess(number of guesses are 5)").lower()
    if(guess in word_to_guess):
        print("correct guess")
        correct_guesses.append(guess)
        if set(correct_guesses) == set(word_to_guess):
            print("Congratulations! You guessed the complete word!")
            break
    else:
        print("incorrect guess")
        guesses=guesses+1
print(f"GAME OVER!\n\nTHE ACTUAL WORD WAS {word_to_guess}")

choice=input("do you want to restart the game(yes,no)").lower()
if(choice=="yes"):
    print("restarting game")
elif(choice=="no"):
    print("thanks for playing")
else:
    print("invalid choice")