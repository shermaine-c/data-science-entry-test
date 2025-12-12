def check_divisibility(num, divisor):
    """
    Task 1
    - Create a function to check if the number (num) is divisible by another number (divisor).
    - Both num and divisor must be numeric.
    - Return True if num is divisible by divisor, False otherwise.
    """
    
    # Check if both inputs are numeric
    if not (isinstance(num, (int, float)) and isinstance(divisor, (int, float))):
        return -1
    
    # Avoid division by zero
    if divisor == 0:
        return False
    
    # Return True if divisible, False otherwise
    return num % divisor == 0
    
# Task 2
# Invoke the function "check_divisibility" using the following scenarios:
# - 10, 2
# - 7, 3

print("Scenario 1 : num is 10, divisor is 2, result is", check_divisibility(10,2))
print()
print("Scenario 2 : num is 7, divisor is 3, result is", check_divisibility(7,3))