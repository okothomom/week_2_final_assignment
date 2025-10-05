# Initialize a list with the first set of elements: 10, 20, 30, 40.
# This is more concise than creating an empty list and calling .append() multiple times.
my_list = [10, 20, 30, 40]

# Insert the value 15 at the second position (index 1).
# The list is now: [10, 15, 20, 30, 40]
my_list.insert(1, 15)

# Extend the list by appending all elements from the list [50, 60, 70].
# This modifies the list in-place.
my_list.extend([50, 60, 70])

# Remove and return the last element from the list using .pop().
# The element '70' is removed.
my_list.pop()

# Sort the list's elements in ascending (numerical) order, modifying the list in-place.
# The list is now: [10, 15, 20, 30, 40, 50, 60]
my_list.sort()

# Find and store the index of the first occurrence of the value 30.
index_of_30 = my_list.index(30)

# Print the found index to the console.
print(f"The index of 30 after sorting is: {index_of_30}")
# Expected output is 3 (since the list is [10, 15, 20, 30, ...])
