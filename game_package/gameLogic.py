
CHOICES: tuple[str] = ('rock', 'paper', 'scissors')

MOVES_EMOJI: dict[str] = {
    'rock': '🪨',
    'paper': '📄',
    'scissors': '✂️'
}
def who_won(UserChoice : str , computerChoice : str) -> str :
    if UserChoice == computerChoice:
        return "tie"
    elif (UserChoice == "rock" and computerChoice=="scissors") or \
        (UserChoice == "paper" and computerChoice=="rock") or \
        (UserChoice == "scissors" and computerChoice=="paper"):
        return "user"
    else: 
        return "computer"
            
def wanna_play_again () -> bool :
    while True :
        continue_or_not : str = input("do you wanna continue playing (yes/no) >>").lower()
        if continue_or_not == "no" :
            return False
        elif continue_or_not == "yes" :
            return True
        else :
            continue
    
    # way not used as it could cause stack overflow
    # if userInput not in mainProperties.CHOICES :
    #     print('invalid input write rock/paper/scissors only')
    #     return get_choice()
    # return userInput

if  __name__ == "__main__" :
    print(who_won("rock","scissors"))
    print(who_won("scissors" , "rock" ))
    print(who_won("rock","rock"))
    print(wanna_play_again())
