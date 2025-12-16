"""
Install the following extensions before proceeding with the Python Foundry training:
    tip: Shortcut: Ctrl + Shift + X (or navigate to the Extensions view on your left sidebar)
Code Extensions:
- Python
- Jupyter Notebook

Consider the following:
1. Setup a Github profile for version control
2. Clone the Training-Python-Foundry repository from GitHub to your local machine

3. Familiarize yourself with the project structure and files in the repository

"""

# %%
"""
HOW TO RUN CODE
Each section marked with # %% is a "cell" that you can run independently.
To run a cell: Click "Run Cell" above it, or press Shift+Enter
"""

# Try it! Click "Run Cell" or press Shift+Enter on this cell
print("Hello! If you see this, you ran your first code!")


# %%
"""
THE PRINT FUNCTION
print() displays output so you can see what your code is doing.
Without print(), code runs silently - you won't see any results.
"""

# This runs, but shows nothing:
5 + 3

# This shows the result:
print(5 + 3)


# %%
# Print text, numbers, and variables
print("Hello")
print(42)
message = "Python is fun"
print(message)


# %%
"""
COMMENTS IN PYTHON
Use # to add notes that Python ignores. Keep comments minimal, good code explains itself.
"""

# This is a comment - Python ignores everything after #
employee_count = 50  # Comments can go at the end of a line too


# %%
"""
NAMING VARIABLES
Good names make comments unnecessary. Python uses snake_case (lowercase with underscores).
"""

# Bad - unclear, needs explanation
x = 50
t = 22.5
f = True

# Good - self-explanatory
employee_count = 50
temperature_celsius = 22.5
is_active = True


# %%
# Naming conventions:
# - Use descriptive names: temperature (not t)
# - Use snake_case: employee_count (not employeeCount)
# - Booleans start with is_ or has_: is_running, has_errors
# - Lists are plural: agents, messages, roles

agents = ["agent1", "agent2"]       # Plural = list
is_connected = True                  # is_ prefix = boolean
max_retries = 10                     # Descriptive name


# %%
"""
INDENTATION IN PYTHON
Python uses indentation (spaces at the start of a line) to group code together.
This is different from most other languages - indentation is required, not optional.
"""

# After a colon :, the next lines must be indented
# The colon says "a block of code follows"

is_sunny = True

if is_sunny:
    print("Go outside!")    # This line is indented (4 spaces)
    print("Enjoy the sun!") # This line is also indented

print("This runs no matter what")  # Not indented = not part of the if block


# %%
# Common mistake: forgetting to indent after a colon
# This would cause an IndentationError:
# if is_sunny:
# print("Go outside!")  # ERROR! Missing indentation
