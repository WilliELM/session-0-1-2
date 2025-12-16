# ❌ WRONG: Infinite loop (forgetting to update)
count = 0
while count < 5:
    print(count)
    # Forgot: count += 1
# This loops forever!

# ✅ CORRECT: Always update the variable
count = 0
while count < 5:
    print(count)
    count += 1


# ❌ WRONG: Modifying list while looping
numbers = [1, 2, 3, 4, 5]
for num in numbers:
    numbers.remove(num)  # BAD!

# ✅ CORRECT: Loop over a copy
for num in numbers[:]:
    numbers.remove(num)


# ❌ WRONG: Off-by-one error
for i in range(10):
    print(i)
# Prints 0-9, not 1-10!

# ✅ CORRECT: Use range(1, 11) for 1-10
for i in range(1, 11):
    print(i)


# ❌ WRONG: Using wrong variable name
fruits = ["apple", "banana"]
for fruit in fruits:
    print(fruits)  # Prints whole list each time!

# ✅ CORRECT: Use the loop variable
for fruit in fruits:
    print(fruit)


# ❌ WRONG: Not indenting loop body
for i in range(5):
print(i)  # IndentationError!

# ✅ CORRECT: Indent everything inside loop
for i in range(5):
    print(i)