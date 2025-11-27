# Set the desired number of rows for the pyramid
rows = int(input())

# Loop through each row number, starting from 1 up to (and including) 4
for i in range(1, rows + 1):
    # Calculate the number of spaces needed for centering: rows - i
    spaces = " " * (rows - i)
    
    # Calculate the number of stars needed (odd numbers: 1, 3, 5, 7...): 2*i - 1
    stars = "*" * (2 * i - 1)
    
    # Print the row by concatenating the spaces and stars
    print(spaces + stars)