# Open the file
with open('dat.txt', 'r') as file:
    lines = file.readlines()  # Read all lines into a list

# Access the 2nd and 4th lines
if len(lines) >= 4:  # Ensure there are at least four lines
    second_line = lines[1].strip()  # 2nd line (index 1)
    fourth_line = lines[3].strip()  # 4th line (index 3)
    print("Second line:", second_line)
    print("Fourth line:", fourth_line)
else:
    print("The file doesn't have enough lines.")
