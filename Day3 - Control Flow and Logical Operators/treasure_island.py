from treasure_art import treasure_icon

def firs_decision():
    decision = input("Type left or right\n").lower()
    if decision == "left":
        print("\nGood decision!\n")
        return 1
    else:
        print('\n Fall into a hole. Game Over.\n')
        return 0
    
def second_decision():
    print("Now you come to a lake. There is an island in the middle of the lake")
    decision = input('Type "wait" to wait for a boat. Type "swim" to swim across\n').lower()
    if decision == "wait":
        print("\nNailed!\n")
        return 1
    else:
        print('\nAttacked by trout. Game Over.\n')
        return 0
    
def third_decision():
    print('You arrive at the island unharmed. There is a house with 3 doors.')
    decision = input('One red, one yellow and one blue. Which color do you choose?\n').lower()
    if decision == "yellow":
        return 1
    elif decision == "red":
        print('\nBurned by fire. Game over\n')
        return 0
    elif decision == "blue":
        print("\nEaten by beasts. Game over.\n")
        return 0
    else:
        print('\nGame over.\n')
        return 0

#Intro to the Treasure Island game
print(treasure_icon)
print(''' 
Welcome to Treasure Island!
Your mission is to find the treasure
You're at a cross road. Where do you want to go?
      ''')
#Star frist user decision
progress = firs_decision()
#Second user deciison if right decision was made in first decision
if progress == 1:
    progress = second_decision()

#Third user deciison if right decision was made in second decision
if progress == 1:
    progress = third_decision()
#Win the game if right decision was made in third decision
if progress == 1:
    print("\nYou have found the Treasure! You Win!\n")




