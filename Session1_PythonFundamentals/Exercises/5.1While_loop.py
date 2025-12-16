# %%
# Exercise: Processing Tasks (Fill-in)
# An agent needs to process 3 tasks. Let's count them!
# Fill in the blanks to make a while loop that counts from 0 to 2
# Note: += 1 means "add 1 to the current value" (same as: tasks_processed = tasks_processed + 1)
# Hint: The loop should run while tasks_processed is less than 3
# -------------------- Your code here ----------------------

tasks_processed = 0
while tasks_processed ___ ___:
    print(f"Processing task {tasks_processed}")
    tasks_processed ___ 1

print("All tasks completed!")

# %%
# Exercise: Counting Retries (Your Turn)
# Create a while loop that counts retry attempts from 0 to 4 (5 total attempts)
# Use a variable called 'retry_count' that starts at 0
# Print "Retry attempt: X" for each attempt
# After the loop, print "Max retries reached"
# Hint: The loop runs while retry_count is less than 5
# -------------------- Your code here ----------------------



# %%
# Exercise: Agent Status Check (Fill-in)
# An agent keeps checking until status_code reaches 100
# Fill in the blanks to create the while loop
# Hint: The loop should continue while status_code is less than 100
# -------------------- Your code here ----------------------

status_code = 95
while ___ < ___:
    print(f"Status: {status_code}")
    status_code += 1        # This adds 1 to status_code each time

print(f"Target reached! Final status: {status_code}")

# %%
# Exercise: Agent Authentication (Fill-in)
# Keep asking for a password until the user enters "agent123"
# Fill in the blanks to create the authentication loop
# Hint: The loop runs while the password is NOT equal to "agent123"
# -------------------- Your code here ----------------------

password = ""
while password ___ ___:
    password = input("Enter agent password: ")

print("Authentication successful!")

# %%
# Exercise: Model Selection (Your Turn)
# Create a while loop that keeps asking the user to select a model
# Keep asking until they enter "Claude"
# Use a variable called 'selected_model' that starts as an empty string ""
# After each input, ask: "Select AI model: "
# When they finally enter "Claude", print "Model selected!"
# Hint: The loop runs while selected_model is not equal to "Claude"
# -------------------- Your code here ----------------------



# %%
# Exercise: Retry Operation (Your Turn)
# Create a while loop that asks "Did the operation succeed? (yes/no): "
# Keep asking until the user enters "yes"
# Use a variable called 'operation_status' that starts as an empty string ""
# After they enter "yes", print "Operation completed successfully!"
# Hint: The loop continues while operation_status is not "yes"
# -------------------- Your code here ----------------------



# %%
# Exercise: Task Counter with Limit (Challenge)
# Create a while loop that processes tasks, but only up to a maximum of 10 tasks
# Start with completed_tasks = 0
# Each iteration should:
# - Print "Task X completed" (where X is the task number)
# - Add 1 to completed_tasks using +=
# After the loop, print "Processing limit reached: 10 tasks completed"
# Hint: What number should completed_tasks be less than?
# -------------------- Your code here ----------------------



# %%
# Exercise: Safe Mode Entry (Challenge)
# An agent needs the correct code "SAFE" to enter safe mode
# Create a counter called 'attempts' starting at 0
# Keep asking for input until they enter "SAFE" OR attempts reaches 3
# Each time through the loop:
# - Ask for input: "Enter safe mode code: "
# - Add 1 to attempts
# After the loop:
# - If the code is "SAFE", print "Safe mode activated"
# - Otherwise print "Max attempts reached. Access denied."
# Hint: The loop runs while BOTH conditions are true (code != "SAFE" AND attempts < 3)
# -------------------- Your code here ----------------------

code = ""
attempts = 0

# Your while loop here



# Check result and print appropriate message
