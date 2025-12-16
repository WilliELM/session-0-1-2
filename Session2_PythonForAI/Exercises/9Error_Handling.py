# %%
# Exercise: Basic Error Catching (Fill-in)
# Fill in the blanks to catch the error when dividing by zero
# Hint: Use try and except
# -------------------- Your code here ----------------------

___:
    tokens = 100 / 0
___:
    print("Error: Division failed!")

# %%
# Exercise: Agent Score Calculation (Your Turn)
# Try to divide 500 by 0 and catch the error
# Print "Cannot calculate score!" if it fails
# Hint: Use try and except blocks
# -------------------- Your code here ----------------------




# %%
# Exercise: Catching ValueError (Fill-in)
# Fill in the blanks to catch the ValueError when converting text to int
# Hint: Write ValueError after except
# -------------------- Your code here ----------------------

try:
    agent_id = int("abc123")
except ___:
    print("Invalid agent ID format!")

# %%
# Exercise: Multiple Error Types (Fill-in)
# Fill in the blanks to catch BOTH ValueError and ZeroDivisionError
# Hint: You need two separate except blocks
# -------------------- Your code here ----------------------

user_input = "zero"

try:
    number = int(user_input)
    result = 100 / number
except ___:
    print("Not a valid number!")
except ___:
    print("Cannot divide by zero!")

# %%
# Exercise: Model Temperature Check (Your Turn)
# Create a variable called temp_setting with value "high"
# Try to convert it to int using int(temp_setting)
# Catch ValueError and print "Temperature must be a number!"
# Then try to divide 50 by 0 in the same try block
# Catch ZeroDivisionError and print "Invalid temperature calculation!"
# Hint: Two except blocks - one for ValueError, one for ZeroDivisionError
# -------------------- Your code here ----------------------



# %%
# Exercise: Getting Error Details (Fill-in)
# Fill in the blanks to capture and print the error message
# Hint: Use "as e" after ValueError to save the error
# -------------------- Your code here ----------------------

try:
    max_tokens = int("unlimited")
except ValueError ___ ___:
    print(f"Error details: {___}")

# %%
# Exercise: Success and Cleanup (Fill-in)
# Fill in the blanks to use else and finally
# else runs if NO error, finally ALWAYS runs
# Hint: else goes after except, finally goes after else
# -------------------- Your code here ----------------------

try:
    capacity = 100 / 10
except ZeroDivisionError:
    print("Cannot divide by zero!")
___:
    print(f"Capacity calculated: {capacity}")
___:
    print("Calculation complete")

# %%
# Exercise: Agent API Call (Challenge)
# Simulate processing an agent response
# Create a variable response = "not_a_number"
# Try to:
# 1. Convert response to int
# 2. Divide 1000 by that number
# Catch ValueError and print "Invalid response format!"
# Catch ZeroDivisionError and print "Response cannot be zero!"
# Use else to print f"Tokens used: {result}" if successful
# Use finally to print "API call complete"
# Hint: Combine try/except ValueError/except ZeroDivisionError/else/finally
# -------------------- Your code here ----------------------


