a = int(input("Enter a number: "))

num = 1
count = 0

while count < a:
    print(num, end=", " if count < a - 1 else "")
    num += 2
    count += 1
