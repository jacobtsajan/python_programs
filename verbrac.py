'''Write a python program to verify if the given input string, combinations of characters '{' and '}', is well formed.'''
letters = input("enter letters:")
count = 0
for i in letters:

    if i == '{':
        count=count+1
    elif i == '}':
        count = count-1

    else:
        print("invalid")
        break
if count == 0:   
        print("well formed")
else:
     print("not well formed")

