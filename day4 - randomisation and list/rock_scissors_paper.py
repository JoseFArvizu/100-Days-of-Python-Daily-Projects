import random
from ascii_art import rock, scissors, paper
import os

def ask_user_4_option():
    while True:
        options = [0, 1, 2]
        try:
            user_choice = int(input("\nWhat do you choose? Type 0 for rock, 1 for paper or 2 for scssors.\n"))
            if user_choice not in options:
                print("Please choose only 0, 1 or 2\n")
            else: 
                return user_choice  
        
        except:
            print("Please type only numbers\n")
        
def game_rules(user_choice, computer_choice):
    if user_choice == computer_choice:
        print('\nIts a Draw\n')
    elif user_choice == 0 and computer_choice == 2:
        print('\nYou win!\n')
    elif user_choice == 1 and computer_choice == 0:
        print('\nYou win!\n')
    elif user_choice == 2 and computer_choice == 1:
        print('\nYou win!\n')
    else:
        print('\nYou Lose!\n')
        

options = ["rock", "paper", "scissors"]
art = [rock, paper, scissors]
while True:
    user_choice = ask_user_4_option()
    computer_choice = random.randint(0, 2)

    print(f'\nYou choose "{options[user_choice]}"')
    print(art[user_choice])
    print (f'Computer choose "{options[computer_choice]}"\n')
    print(art[computer_choice])

    game_rules(user_choice, computer_choice)

    continue_game = input('Do you want to play again? "y" for yes or "n" for no \n')
    if continue_game == 'y':
        os.system('cls')
    else:
        break



