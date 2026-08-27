# ~~~~~~~~~~~~~~~~~~~~~~~~~~~
# CODE PLAN
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~
# I. Welcome/Options Menu
#   - Start
#   - Stats
#   - Settings
#   - Exit
# II. Start
#   - Display move choices
#   - Convert the player move to a number
#   - Get computer choice
#   - Compare the two
#   - Display the winner message
#   - Log win/loss
#   - Prompt another game (exit returns to welcome menu)
# III. Stats - Display win/loss record  
#   - Organize by difficuty
#   - Exit returns to welcom menu
# IV. Settings
#   - Change the computer difficutly (easy is default)
#   - Reset stats
#   - Exit returns to welcome menu


# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# HELPER FUNCTIONS AND IMPORTS
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~
import random


def displayWelcomeMenu():
    print("")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print("")
    print("        ROCK, PAPER, SCISSORS")
    print("")
    print("             1. Play")
    print("             2. Stats")
    print("             3. Settings")
    print("             4. Exit")
    print("")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print("")

     
def playGame():

    validPlayerMove = False
    while not validPlayerMove:
        displayMoves()
        playerMove = input(" --> ").lower()

        if playerMove in ["1", "1.", "1 Rock", "1. Rock", "Rock"]:
            playerMove = 0
            validPlayerMove = True
        elif playerMove in ["2", "2.", "2 Paper", "2. Paper", "Paper"]:
            playerMove = 1
            validPlayerMove = True
        elif playerMove in ["3", "3.", "3 Scissors", "3. Scissors", "Scissors"]:
            playerMove = 2
            validPlayerMove = True            
        elif playerMove == "dynamite":
            playerMove = 3
            validPlayerMove = True            
        else:
            print("")
            print("Invalid choice - please try again!")

    compMove = random.randint(0, 2)
    result = determineWinner(playerMove, compMove)
    winnerMessage(result, playerMove, compMove)
    


def displayMoves():
    print("")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print("")
    print("        CHOOSE A MOVE!")
    print("")
    print("             1. Rock")
    print("             2. Paper")
    print("             3. Scissors")
    print("")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print("")


def determineWinner(pMove, cMove):
    return (((pMove - cMove + 1) % 3) - 1) + (2 * (pMove // 3))


def winnerMessage(result, pMove, cMove):
    moves = {0: "rock",
             1: "Paper",
             2: "Scissors",
             3: "Dynamite"}
    
    messages = {-1:f"You Lose! You chose {moves[pMove]} and the computer chose {moves[cMove]}",
                0:f"You and the computer chose {moves[pMove]} - you tied!",
                1:f"You Won! You chose {moves[pMove]} and the computer chose {moves[cMove]}"}

    print(messages[result])



def displayStats():
    pass


def displaySettings():
    pass


# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# MAIN FUNCTION DEFINITION
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~
def main():
    options = {1: playGame,
               2: displayStats,
               3: displaySettings}


    appOn = True
    while appOn:

        validUserChoice = False
        while not validUserChoice:
            displayWelcomeMenu()
            userChoice = input(" --> ").lower()
            
            if userChoice in ["1", "1.", "1 Play", "1. Play", "play", "resume"]:
                userChoice = 1
                validUserChoice = True
            elif userChoice in ["2", "2.", "2 Stats", "2. Stats", "stats"]:
                userChoice = 2
                validUserChoice = True
            elif userChoice in ["3", "3.", "3 Settings", "3. Settings", "settings"]:
                userChoice = 3
                validUserChoice = True
            elif userChoice in ["4", "4.", "4 Exit", "4. Exit", "quit", "exit"]:
                validUserChoice = True            
            else:
                print("")
                print("Invalid choice. Please choose again.")

        if userChoice in options.keys():
            options[userChoice]()
        else:
            appOn = False



# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# MAIN FUNCTION CALL
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~
main()