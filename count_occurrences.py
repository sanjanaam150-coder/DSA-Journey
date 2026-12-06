arr = [10, 20, 10, 30, 10, 40]

key = int(input("Enter element: "))

count = 0

for num in arr:
    if num == key:
        count += 1

print("Number of occurrences:", count)
