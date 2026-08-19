def display_inverted_pyramid(total_dots):
    # Calculate the number of rows in the inverted pyramid
    rows = 0
    while total_dots >= (rows + 1):
        total_dots -= (rows + 1)
        rows += 1

    # Reset total_dots for printing
    total_dots = total_dots + (rows * (rows + 1)) // 2

    # Print the inverted pyramid
    for i in range(rows, 0, -1):
        print(' ' * (rows - i), end='')  # Print leading spaces
        print('. ' * i)  # Print dots

# Get user input
try:
    user_input = int(input("Enter the total number of dots: "))
    if user_input < 0:
        print("Please enter a non-negative integer.")
    else:
        display_inverted_pyramid(user_input)
except ValueError:
    print("Invalid input. Please enter a valid integer.")  
