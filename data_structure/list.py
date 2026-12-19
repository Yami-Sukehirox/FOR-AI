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



# COMMON MISTAKES
# Wrong
fruits = ["apple", "banana"]
print(fruits[2])  # IndexError!

# Right - check length first
if len(fruits) > 2:
    print(fruits[2])


# Modifying while looping
# Wrong - changes list size during loop
numbers = [1, 2, 3, 4]
for num in numbers:
    if num == 2:
        numbers.remove(num)  # Dangerous!

# Right - use list comprehension
numbers = [num for num in numbers if num != 2]

# Shallow copy issues
# Wrong - both variables point to same list
list1 = [1, 2, 3]
list2 = list1
list2.append(4)
print(list1)  # [1, 2, 3, 4] - changed!

# Right - make a copy
list1 = [1, 2, 3]
list2 = list1.copy()
list2.append(4)
print(list1)  # [1, 2, 3] - unchanged