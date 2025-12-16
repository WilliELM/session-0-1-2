# A for loop goes through every element in a list
# it lets you repeat code multiple times without writing it over and over
# there is two main types: for loop and while loop

# %%
# without a loop
print("Hello")
print("Hello")
print("Hello")



# %%
# with a loop, runs 3 times with i(index) 0, 1, 2
for i in range(3):
    print("Hello")



# %%
# LOOP WITH IF STATEMENT: if this ... is true, then do this ...
# An agent checks its status

# without loop (repetitive!)
agent_status = "active"
if agent_status == "active":
    print("Agent is running")

agent_status = "inactive"
if agent_status == "active":
    print("Agent is running")

agent_status = "active"
if agent_status == "active":
    print("Agent is running")



# %%
# with loop (much better!) (notice we used a list for this loop)
# we also use an else statement:
# else statement means: if nothing else above was true, then do this...
agent_statuses = ["active", "inactive", "active"]

for status in agent_statuses:
    if status == "active":
        print("Agent is running")
    else:
        print("Agent is stopped")

# %%
