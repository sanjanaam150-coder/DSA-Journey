string = input("Enter a string: ")

for ch in set(string):
    if string.count(ch) > 1:
        print(ch)
