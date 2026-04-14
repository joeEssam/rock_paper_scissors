import random
import sys
from game_package import userFuncs , gameLogic 

# declaration of main variables
x : bool= True
userScore : int = 0
computerScore : int = 0

# main loop that repeats the game
while x :
    # generating the choice of the computer
    random_choice: str = random.choice(gameLogic.CHOICES)

    user_choice : str = userFuncs.get_choice()
    # the UI showing the choices
    print(f"\nyou chose : {gameLogic.MOVES_EMOJI[user_choice]}\ncomputer chose : {gameLogic.MOVES_EMOJI[random_choice]}")

    winner : str = gameLogic.who_won(user_choice,random_choice)
    if winner == 'user' :
        userScore += 1
    elif winner == "computer" :
        computerScore += 1
        
    # UI showing the scores
    print(f"""your score is : {userScore}\nand the computer's score is : {computerScore}""")
    
    # asking for the repetition of the game or not 
    x = gameLogic.wanna_play_again()
    print("-"*50 + "\n")

print(f"""\nyour final score is : {userScore}\nand the computer's final score is : {computerScore}""")

if userScore > computerScore : 
    print("\nyou are the champion of this game!")
elif userScore < computerScore :
    print("\nunfortunately you have lost ,buddy")
else : 
    print('are you a robot !? you both have the same score !')

print('\nthanks for playing!!!')

sys.exit()