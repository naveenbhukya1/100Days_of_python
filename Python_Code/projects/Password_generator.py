import random

letters = [
    'a','b','c','d','e','f','g','h','i','j','k','l','m',
    'n','o','p','q','r','s','t','u','v','w','x','y','z',
    'A','B','C','D','E','F','G','H','I','J','K','L','M',
    'N','O','P','Q','R','S','T','U','V','W','X','Y','Z'
]
numbers = ['0','1','2','3','4','5','6','7','8','9']
symbols = ['!','#','$','%','&','(',')','*','+','_']

nr_letters = int(input("How many letters would you like in your password?\n"))
nr_numbers = int(input("How many numbers would you like?\n"))
nr_symbols = int(input("How many symbols would you like?\n"))

# easy level

# generating password
# password = "" #initialing the variable as empty
#
# for char in range(0,nr_letters):
#     password += random.choice(letters)
#
# for char in range(0,nr_numbers):
#     password += random.choice(numbers)
#
# for char in range(0,nr_symbols):
#     password += random.choice(symbols)
#
# print(f"Your password is: {password}")

# Hard level
# generating password
password_list = [] #initialing the empty list

for char in range(0,nr_letters):
    password_list.append(random.choice(letters))

for char in range(0,nr_numbers):
    password_list.append(random.choice(numbers))

for char in range(0,nr_symbols):
    password_list.append(random.choice(symbols))

# Shuffle for randomness
random.shuffle(password_list)
# print(password_list)

# converting the list into string
# password = ""
# for items in password_list:
#     password += items
# print(f"Your password is: {password}")

# Convert list to string
password = "".join(password_list)
print(f"Your password is: {password}")