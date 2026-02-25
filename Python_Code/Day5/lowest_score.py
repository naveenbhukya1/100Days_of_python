student_score = [145, 178, 192, 134, 167, 189, 120, 156, 98, 172]

lowest_score = student_score[0]   # start with the first score as the initial lowest

for score in student_score:       # loop through each score in the list
    if score <= lowest_score:     # check if current score is smaller than lowest_score
        lowest_score = score      # update lowest_score to the current score

print(lowest_score)   # prints 98