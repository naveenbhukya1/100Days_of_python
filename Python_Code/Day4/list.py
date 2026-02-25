# list
states_of_india = ["Andhra Pradesh", "Arunachal Pradesh", "Assam", "Bihar", "Chhattisgarh",
                   "Goa", "Gujarat", "Haryana", "Himachal Pradesh", "Jharkhand"]
# print(len(states_of_india))

# updating a value
states_of_india[0] = "Telangana"
print(states_of_india)

# accessing a value
print(states_of_india[-1]) # accessing last element
print(states_of_india[2])  # accessing 3rd element
print(states_of_india[2:5]) # accessing elements from index 2 to 4
print(states_of_india[:4])  # accessing elements from start to index 3
print(states_of_india[3:])  # accessing elements from index 3 to end
print(states_of_india[-4:]) # accessing last 4 elements
# print(states_of_india[::2]) # accessing elements with step size 2
print(states_of_india[::-1]) # accessing elements in reverse order

# adding a value
states_of_india.append("ANdhra Pradesh") # adds at the end
print(states_of_india)
states_of_india.insert(2, "Punjab") # adds at specific index
print(states_of_india)

# removing a value
states_of_india.remove("Goa") # removes specific value
print(states_of_india)
popped_state = states_of_india.pop() # removes last value and returns it
print(popped_state)
print(states_of_india)
deleted_state = states_of_india.pop(3) # removes value at specific index and returns it
print(deleted_state)    

print(states_of_india)

# sorting a list
states_of_india.sort() # sorts the list in ascending order
print(states_of_india)
states_of_india.sort(reverse=True) # sorts the list in descending order
print(states_of_india)

# reversing a list
states_of_india.reverse() # reverses the list
print(states_of_india)