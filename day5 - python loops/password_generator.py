import random

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print('Welcom to the PyPassword Genereator!\n')
user_letters = int(input('\nHow many letters would you like in yout password?\n'))
user_symbols = int(input('\nHow many symbols would you like?\n'))
user_numbers = int(input('\nHow many numbers do you want?\n'))

password = []
for l in range(user_letters):
    random_number = random.randint(0,len(letters) - 1)
    password.append(letters[random_number])

for s in range(user_symbols):
    random_number = random.randint(0, len(symbols) -1)
    password.append(symbols[random_number])

for n in range(user_numbers):
    random_number = random.randint(0, len(numbers) -1)
    password.append(numbers[random_number])

random.shuffle(password)

final_password = ''.join(password)
print(final_password)
