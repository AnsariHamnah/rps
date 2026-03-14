import random

def win(player, opponent):
    if (player == 'r' and opponent == 's') or \
       (player == 's' and opponent == 'p') or \
       (player == 'p' and opponent == 'r'):
        return True
    return False


def play():
    user = input("Enter 'r' for rock, 'p' for paper, 's' for scissors: ")
    computer = random.choice(['r', 'p', 's'])

    print("Computer chose:", computer)

    if user == computer:
        return "It's a tie"

    if win(user, computer):
        return "You won!!"

    return "You lost but don't worry you can play again"


choice = ""

while choice != "stop":
    choice = input("Press any key to play or type 'stop' to quit: ")
    
    if choice != "stop":
        print(play())