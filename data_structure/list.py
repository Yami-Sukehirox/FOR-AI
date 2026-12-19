# Accessing items

fruits = ["apple", "banana", "orange"]

# Get items
print(fruits[1])

# # Slicing 
print(fruits[0:2])

# Changing list
fruits[0] = "mango"

print(fruits)

# Add items 
fruits.append("grape")
fruits.insert(1, "Kiwi")

# Remove items
fruits.remove("banana")
last = fruits.pop()
del fruits[0]


# LIST METHODS
numbers = [3, 1, 4, 1, 5, 9]

# Information
print(len(numbers))         # 6 (length)
print(numbers.count(1))     # 2 (count occurrences)
print(numbers.index(4))     # 2 (find position)

# Sorting
numbers.sort()              # Sort in place
print(numbers)              # [1, 1, 3, 4, 5, 9]

numbers.reverse()           # Reverse order
print(numbers)              # [9, 5, 4, 3, 1, 1]

# Copy
new_list = numbers.copy()   # Create a copy

# CHECKING LIST
phone = ["apple", "samsung", "vivo"]

# Check if item exists
if "apple" in fruits:
    print("Found apple!")

# Check if list is empty
if phone:
    print("List has items")
else:
    print("List is empty")