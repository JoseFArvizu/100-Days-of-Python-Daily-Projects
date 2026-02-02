import os
os.system("cls")

print("WELCOM TO THE TIP CALCULATOR\n")

while True:
    bill = input("What was the total bill? $\n")
    try:
        bill = float(bill)
        break
    except:
        print("Please type numerical characters only please\n")


while True:
    tip = input("\nHow much tip would you like to give? 10%, 12%, or 15%?\n")

    try:
        tip = int(tip)

        if tip == 10 or tip == 12 or tip == 15:
            break
        else:
            print("\nPlease choose 10%, 12%, or 15%\n")
    except:
        print("\nPlease type numerical characters only please\n")

while True:
    split = input("Do you wish to split the bill? y/n\n")

    if split == "y":
        split_number = input("How many people to split he bill? \n")

        try:
            split_number = int(split_number)
            break
        except:
            print("\nPlease provide an integer number character only\n")

    elif split == "n":
        break
    else:
        print('\nPlease type "y" for yes or "n" for n\n')
    

tip = tip / 100
tip = bill * tip
bill = bill + tip
part_per_person = bill / split_number


print(f"Each person should pay: ${round(part_per_person, 2)}")

