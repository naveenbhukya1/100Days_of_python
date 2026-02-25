total = 0

start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

num = start

while num <= end:
    total += num
    num += 1

print("Total sum:", total)
