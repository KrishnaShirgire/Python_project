# ROCK PAPER SESOR
import random
l1=["rock","paper","sesor"]
r_e=random.choice(l1)
print("choices:",l1,"\nEnter 'exit' to exit the game")
print("*****WELCOME TO THE GAME*****")
while True:
    inp=input("Enter your choice:")
    if inp=="exit":
        break
    elif inp not in l1:
        print("pls,enter valid choice")
        continue
    elif inp!=r_e:
        if inp=="rock":
            print("My choice is :",r_e)
            if r_e=="paper":
                print("You lost")
            else:
                print("You win")
        elif inp=="paper":
            print("My choice is :",r_e)
            if r_e=="sesor":
                print("You lost")
            else:
                print("You win")
        else:
            print("My choice is :",r_e)
            if r_e=="rock":
                print("You lost")
            else:
                print("You win")
    else:
        print("My choice is :",r_e)
        print("Match draw!")
print("Thank you for playing the game")