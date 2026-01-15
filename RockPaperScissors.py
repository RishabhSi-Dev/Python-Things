import random
def get_user_choice():
    print("CHOOSE YOUR MOVE: ")
    print("1. ROCK")
    print("2. PAPER")
    print("3. SCISSORS")
    try:
        choice = int(input("ENTER THE NUMBER OF YOUR CHOICE: "))
    except ValueError:
        print("INVALID INPUT! ENTER ONLY 1, 2 OR 3")
        return get_user_choice()
    if choice == 1:
        return "ROCK"
    elif choice == 2:
        return "PAPER"
    elif choice == 3:
        return "SCISSORS"
    else:
        print("INVALID CHOICE. PLEASE TRY AGAIN")
        return get_user_choice()
def get_computer_choice():
    choices = ['ROCK', 'PAPER', 'SCISSORS']
    return random.choice(choices)
def determine_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        print("IT'S A TIE!")
    elif (user_choice == 'ROCK' and computer_choice == 'SCISSORS') or \
            (user_choice == 'PAPER' and computer_choice == 'ROCK') or \
            (user_choice == 'SCISSORS' and computer_choice == 'PAPER'):
        return "YOU WIN!"
    else:
        return "COMPUTER WINS!"
def play_game():
    user_choice = get_user_choice()
    computer_choice = get_computer_choice()
    print("YOU CHOSE", user_choice)
    print("COMPUTER CHOSE", computer_choice)
    result = determine_winner(user_choice, computer_choice)
    print(result)
while True:
    play_game()
    again = input("\nPLAY AGAIN (Y/N): ").upper()
    if again != "Y":
        print("BYE BYE")
        break