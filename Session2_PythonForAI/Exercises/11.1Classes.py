# %%
# Exercise: Creating a Basic Class (Fill-in)
# Fill in the blanks to create a class called Task
# Hint: Use the class keyword followed by the class name
# -------------------- Your code here ----------------------

___ Task:
    pass

# Create an object from the class
my_task = Task()
print(my_task)

# %%
# Exercise: Creating Your First Class (Your Turn)
# Create a class called AIModel
# Then create an object from it called gpt4
# Print the object to see it's an AIModel object
# Hint: Use "class AIModel:" with pass inside, then create object with AIModel()
# -------------------- Your code here ----------------------



# %%
# Exercise: Adding Attributes (Fill-in)
# Fill in the blanks to add attributes to the agent object
# Hint: Use dot notation (object.attribute = value)
# -------------------- Your code here ----------------------

class Agent:
    pass

agent = Agent()
agent.___ = "Claude"
agent.___ = "gpt-4"

print(f"Agent: {agent.name}, Model: {agent.model}")

# %%
# Exercise: Model Configuration (Your Turn)
# Create a class called Model
# Create an object from it called my_model
# Add these attributes to my_model:
# - name: "GPT-4"
# - temperature: 0.7
# - max_tokens: 1000
# Print all three attributes using f-strings
# Hint: object.attribute = value for each attribute
# -------------------- Your code here ----------------------



# %%
# Exercise: Multiple Objects (Fill-in)
# Fill in the blanks to create two separate agent objects
# Each with different attributes
# Hint: Create two objects, each gets its own attributes
# -------------------- Your code here ----------------------

class Agent:
    pass

agent1 = ___()
agent1.name = "___"
agent1.task = "help users"

agent2 = ___()
agent2.name = "___"
agent2.task = "write content"

print(f"Agent 1: {agent1.name} - {agent1.task}")
print(f"Agent 2: {agent2.name} - {agent2.task}")

# %%
# Exercise: AI Models Comparison (Your Turn)
# Create a class called AIModel
# Create TWO objects from it:
# - claude with attributes: name="Claude", tokens=100000
# - gpt with attributes: name="GPT-4", tokens=8000
# Print a comparison: "[name]: [tokens] tokens" for each
# Hint: Create class, then create two separate objects, add attributes to each
# -------------------- Your code here ----------------------



# %%
# Exercise: Agent Team (Challenge)
# Create a class called TeamMember
# Create THREE objects representing different agents:
# - analyst: name="Data Analyst", specialty="data analysis"
# - writer: name="Content Writer", specialty="writing"  
# - coder: name="Code Helper", specialty="programming"
# Print each team member's name and specialty
# Hint: Same class, three different objects, each with their own attributes
# -------------------- Your code here ----------------------



# %%
# Exercise: Model Registry (Challenge)
# Create a class called Model
# Create objects for these AI models with their token limits:
# - GPT-3.5: 4000 tokens
# - GPT-4: 8000 tokens
# - Claude: 100000 tokens
# Store them in a list called models
# Loop through the list and print: "[name] supports [tokens] tokens"
# Hint: Create class, create three objects, add to list, use "for model in models:" loop
# -------------------- Your code here ----------------------


