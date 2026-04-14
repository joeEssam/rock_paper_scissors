from . import gameLogic

def get_choice() -> str :
    while True :
        userInput : str = input(f"Please enter rock {gameLogic.MOVES_EMOJI['rock']} , paper {gameLogic.MOVES_EMOJI['paper']} , or scissors {gameLogic.MOVES_EMOJI['scissors']} :").lower()
        if userInput in gameLogic.CHOICES :
            return userInput
        else :
            print('invalid input write rock/paper/scissors only')

if __name__ == "__main__" :
    print(get_choice())