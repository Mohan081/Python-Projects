import random

number_to_guess=random.randint(1,100)
number_of_attempts=0

print("Welcome to the number guessing game!\nI'm thinking of a number between 1 to 100")

userchoice=input("Choose difficulty. Type 'Easy' or 'Hard':").upper()


if userchoice=="EASY":
    number_of_attempts=10

elif userchoice=="HARD":
    number_of_attempts=5

else:
    print("Invalid Input")
    exit(0)

while(number_of_attempts>0):
    print(f"You have {number_of_attempts} attempts to guess the number.")
    userinput=int(input("Enter your guess:"))
    number_of_attempts-=1
    if userinput==number_to_guess:
        print("You guessed the number")
        exit(0)

    elif userinput>number_to_guess:
        print("Too High!! Guess Again...")

    elif userinput<number_to_guess:
        print("Too Low!! Guess Again...")

    print("\n")

print("You Lost. Unable to Guess.")