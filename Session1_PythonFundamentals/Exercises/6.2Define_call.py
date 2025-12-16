


# %%
# Exercise: Create Your First Function
# Create a function that prints "Agent started"

# Fill in the blanks to define and call the function
# -------------------- Your code here ----------------------

def ___():
    print("Agent started")

# Call the function
___()

# Expected output:
# Agent started





# %%
# Exercise: Function with One Parameter
# Create a function that prints an agent name

# Fill in the blanks
# -------------------- Your code here ----------------------

def print_agent_name(___):
    print(f"Agent name: {___}")

# Call the function
print_agent_name("SensorBot")

# Expected output:
# Agent name: SensorBot





# %%
# Exercise: Function with Two Parameters
# Create a function that prints agent name and status

# Fill in the blanks
# -------------------- Your code here ----------------------

def show_agent_info(name, ___):
    print(f"{___} is {status}")

# Call the function
show_agent_info("AlarmBot", "active")

# Expected output:
# AlarmBot is active



# %%
# Exercise: Function with Return Value
# Create a function that doubles a number and returns it

# Fill in the blanks
# -------------------- Your code here ----------------------

def double_value(number):
    result = number ___ 2
    ___ result

# Call the function and save result
doubled = double_value(15)
print(doubled)

# Expected output:
# 30



# %%
# Exercise: Calculate Cost
def calculate_cost(tokens_used, cost_per_1000_tokens):
    """Calculate the cost of tokens used"""
    cost = (___/ 1000) * ___        # Write the parameter names
    return cost

# Test it
cost = calculate_cost(___, ___)               # Write a tokens_used value and cost_per_1000_tokens value
print(f"Cost: ${cost:.3f}")                     # Something like 1500 and 0.02
# %%


