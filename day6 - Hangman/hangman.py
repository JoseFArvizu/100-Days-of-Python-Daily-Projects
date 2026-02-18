from words import word_list
from hangman_art import stages, logo
import random


#Select the word for thi game
word_list_len = len(word_list)-1
game_word = word_list[random.randint(0,word_list_len)]

guess = []
art_stages = -1
life = 6
for i in game_word:
    guess.append('_')

print(logo)
#print(game_word)


while life > 0:

    if '_' not in guess:
        print("YOU WON!")
        break

    else: 
        print('Word to guess: ' + ''.join(guess))
        user_guess = input("Guess a letter: ").lower()

        if user_guess in guess:
            print('Your already guessed that letter')

        elif user_guess not in game_word:
            print(f"You guessed {user_guess}, that's not in the word. You lose a life")
            art_stages = art_stages - 1
            life = life - 1
            print(stages[art_stages])

        else:
            for letter in range(len(game_word)):
                if user_guess == game_word[letter]:
                    guess[letter] = user_guess
                    print(''.join(guess))
                    print(stages[art_stages])


        print(f'*********************** {life}/6 Lives left ***********************\n')

if life == 0:
    print(f'You loss. The word was: {game_word}')