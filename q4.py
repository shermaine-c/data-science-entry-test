def string_reverse(s):
    """
    Task 1
    - Create a function that reverses a given string (s).
    - s must be a string.
    - Return the reversed string.
    """
 # Check if s is a string
    if not isinstance(s, str):
        return -1
    
    # Return the reversed string
    return s[::-1]
    print("Current Value: ", s)
    
# Task 2
# Invoke the function "string_reverse" using the following scenarios:
# - "Hello World"
# - "Python"
print("Original string: Hello World")
print("Reversed string: ", string_reverse("Hello World"))
print()
print("Original string: Python")
print("Reversed string: ", string_reverse("Pyton"))