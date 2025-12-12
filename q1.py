def swap(x, y):

    """
    Task 1
    - Create a function that would swap the value of x and y using only x and y as variables.
    - x and y must be numeric.
    - Return -1 if x and y is not numeric, and
    - print the swapped values if both x and y are numeric.
    """

# Check if both x and y are numeric
# "isinstance" is used instead of "type" as it returns a boolean value
    if not (isinstance (x, (int, float)) and isinstance (y, (int, float))):
        return -1
    
    # Swap using x and y (no temp variable)
    print("Initial value of x is", x, "and value of y is", y)
    x = x + y
    y = x - y
    x = x - y
    
    # Print the swapped value of x and y if they are numeric 
    print("Swapped Values: ")
    print("x = ", x)
    print("y = ", y)
    
swap(7,8)

