# Error Handling: try/except to catch errors
# Without error handling, your program crashes and stops
# With error handling, you can handle problems and keep running

# %%
# Basic try/except
try:
    result = 10 / 0                 # This will cause an error
except:
    print("Something went wrong")   # This runs instead of crashing

# %%
# Catching specific error types - better approach
try:
    score = 100 / 0
except ZeroDivisionError:
    print("Cannot divide by zero!")

try:
    temperature = int("hot")        # Can't convert "hot" to a number
except ValueError:
    print("Not a valid number!")

# %%
# Multiple except blocks
user_input = "abc"

try:
    number = int(user_input)
    result = 100 / number
except ValueError:
    print("Error: Not a valid number!")
except ZeroDivisionError:
    print("Error: Cannot divide by zero!")

# %%
# Getting error information with "as e"
try:
    tokens = int("invalid")
except ValueError as e:
    print(f"Error message: {e}")

# %%
# else and finally
try:
    result = 10 / 2
except ZeroDivisionError:
    print("Cannot divide by zero!")
else:
    print(f"Success: {result}")      # Runs if NO error
finally:
    print("Cleanup complete")        # ALWAYS runs