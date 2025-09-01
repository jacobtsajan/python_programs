'''Count the number of valleys. 
You are given a string that represent steps in combination of U and D characters.
U represents to take a step up in level. 
D represents to take a step down in level.

You always start at sea level.
A valley is a dip from sea level and back to sea level.'''

def count_valleys(steps):
    sea_level = 0
    current_level = 0
    valley_count = 0

    for step in steps:
        if step == 'U':
            current_level += 1
        elif step == 'D':
            current_level -= 1

        
        if current_level == sea_level and step == 'U':
            valley_count += 1

    return valley_count

steps = input("enter terrain:")
print("Number of valleys:", count_valleys(steps))
