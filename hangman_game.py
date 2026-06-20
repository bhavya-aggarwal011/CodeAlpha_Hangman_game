import random
words= ["coding","handwriting","shampoo","clothes","bagppack"]
chose_word= random.choice(words)
attempts=6
guessed_letter=[]
print("Hangman Game.")
while(attempts>0):
    current_word=""
    for letter in chose_word:
        if letter in guessed_letter:
            current_word += letter + " "
        else:
            current_word+="_ "
    print("The Word: ",current_word)
    print("Chances left: ",attempts)
    if("_" not in current_word):
        print("Congratulations! You have successfully guessed the word.")
        break
    guess= input("Enter a letter: ").lower()
    if(len(guess)!=1 or not guess.isalpha()):
        print("Type a single and valid alphabet")
        continue
    if guess in guessed_letter:
        print("You already guessed that letter.")
        continue
    guessed_letter.append(guess)
    if guess in chose_word:
        print("Correct guess!")
    else:
        attempts-=1
        print("Wrong guess!")
if attempts==0:
    print("Game Over")
    print("Word was ",chose_word)