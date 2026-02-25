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

total_length = nr_numbers + nr_symbols + nr_letters
# print(total_length)

# # finding the length of password
# length_of_password = len(password)
# print(length_of_password)

# password validation
if total_length < 8:
    print("Password must contain at least 8 characters.")
else:
    password_list = []

    for char in range(0, nr_letters):
        password_list.append(random.choice(letters))

    for char in range(0, nr_numbers):
        password_list.append(random.choice(numbers))

    for char in range(0, nr_symbols):
        password_list.append(random.choice(symbols))

    random.shuffle(password_list)

    # converting list in string
    password = "".join(password_list)
    print(f"Your password is: {password}")