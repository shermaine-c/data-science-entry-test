def update_dictionary(dct, key, value):
    """
    Task 1
    - Create a function that updates a dictionary (dct) with a new key-value pair.
    - If the key already exists in dct, print the original value, then update its value.
    - Return the updated dictionary.
    """
    
    # Check if dct is indeed a dictionary
    if not isinstance(dct, dict):
        return -1

    # If key exists, print the original value
    if key in dct:
        print(f"Original value for '{key}': {dct[key]}")

    # Update or add the key-value pair
    dct[key] = value

# Task 2
# Invoke the function "update_dictionary" using the following scenarios:
# - {}, "name", "Alice"
# - {"age": 25}, "age", 26

# Defining the values to the key in thisdict. 
thisdict = {
    "name" : "Alice", 
    "age" : 25
}
# Displaying the original key-value pairs of thisdict, and update the value of the "age" key
print(thisdict)
update_dictionary(thisdict,"age", 26)

#Display the updated key-value pairs of thisdict
print("Updated value of dictionary:", thisdict)