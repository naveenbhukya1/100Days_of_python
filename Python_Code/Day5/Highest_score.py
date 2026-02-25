student_score = [145, 178, 192, 134, 167, 189, 120, 156, 98, 172]

highest_score = 0  # start with 0 as the initial highest score

for score in student_score: # loop through each score in the list

    if score >= highest_score: # check if current score is greater than or equal to highest_score

        highest_score = score #update highest_score to the current score

print(highest_score) #printing the highest score

# another version using buit-in function
# print(max(student_score))

# highest_score = sorted(student_score)[-1]
#
# print(highest_score)
