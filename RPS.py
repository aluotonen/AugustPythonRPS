# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# HELPER FUNCTIONS AND IMPORTS
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
import random


def greeting ():
    print("")
    print("Welcome to Rock, Paper, Scissors!")
    print("")


def determineWinner(pChoice, cChoice):    
    if pChoice == cChoice:
        print("")
        print("It's a tie!")
    elif (pChoice == "rock" and cChoice == "scissors") or (pChoice == "paper" and cChoice == "rock") or (pChoice == "scissors" and cChoice == "paper"):
        print("")
        print("You win!")
    elif pChoice == "dynamite":
        print("")
        print("You win! Dynamite beats everything!")
    else:
        print("")
        print("Computer wins!")


def getWinningMove(pChoice):
    if pChoice == "rock":
        return "paper"
    elif pChoice == "paper":
        return "scissors"
    elif pChoice == "scissors":
        return "rock"
    


# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# MAIN FUNCTION DEFINITION
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

# 1. Take in a player choice (x)
#    a. Verify they chose rock, paper, or scissors (x)
# 2. Get a choice from the computer (x)
# 3. Compare the choices and determine the winner (x)
# 4. Prompt the next game (x)

def main():
    appOn = True
    while appOn:
        greeting()

        validPlayerInput = False
        while not validPlayerInput:
            print("")
            print("Make a choice (rock/paper/scissors)")
            playerChoice = input(" --> ").lower()
            if playerChoice in ["rock", "paper", "scissors", "dynamite"]:
                validPlayerInput = True
            else:
                print("Invalid choice - choose again!")

        compChanceToKnow = random.random()
        print (compChanceToKnow)
        if compChanceToKnow <= .3:
            computerChoice = getWinningMove(playerChoice)
        else:
            computerChoice = random.choice(["rock", "paper", "scissors"])
        print(computerChoice)

        determineWinner(playerChoice, computerChoice)

        validNextGame = False
        while not validNextGame:
            print("")    
            print("Would you like to play another game? (y/n)")
            anotherGame = input(" --> ").lower()
            if anotherGame in ["y", "yes", "Sure", "ok", "okay", "no", "n", "exit", "quit"]:
                validNextGame = True
            else:
                print("Invaldid choice - choose again!")

        if anotherGame in {"n", "no", "Nope", "nah"}:
            appOn = False
                           
          

# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# MAIN FUNCTION CALL
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
main()