inputArr = list(map(int, input().rstrip().split(' ')))

searchElement = int(input())

found = False
for i in inputArr:
    if i == searchElement:
        found = True
        break

print("element found" if found else "element not found")