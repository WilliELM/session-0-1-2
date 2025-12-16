# %%
# Exercise: Basic Constructor (Fill-in)
# Fill in the blanks to create a constructor that sets up name and model
# Hint: Use def __init__(self, ...) and self.attribute = parameter
# -------------------- Your code here ----------------------

class Agent:
    def ___(self, name, model):
        self.name = ___
        self.model = ___

agent = Agent("Helper", "gpt-4")
print(f"{agent.name} uses {agent.model}")

# %%
# Exercise: Model Constructor (Your Turn)
# Create a class called Model with a constructor
# The constructor should take two parameters: name and max_tokens
# Store them as self.name and self.max_tokens
# Create an object: gpt4 = Model("GPT-4", 8000)
# Print: "[name] supports [max_tokens] tokens"
# Hint: def __init__(self, name, max_tokens): then self.name = name
# -------------------- Your code here ----------------------



# %%
# Exercise: Understanding self (Fill-in)
# self refers to the object being created
# Fill in the blanks to use self correctly
# Hint: self.attribute stores the value in THIS object
# -------------------- Your code here ----------------------

class Task:
    def __init__(self, title, priority):
        ___.title = title
        ___.priority = priority

task = Task("Deploy agent", "high")
print(f"Task: {task.title}, Priority: {task.priority}")

# %%
# Exercise: Agent Configuration (Your Turn)
# Create a class called AgentConfig with a constructor
# The constructor should take: name, temperature, max_tokens
# Store all three using self
# Create an object: config = AgentConfig("Writer", 0.8, 2000)
# Print all three attributes
# Hint: Three parameters, three self.attribute assignments
# -------------------- Your code here ----------------------



# %%
# Exercise: Constructor with Print (Fill-in)
# Constructors can run code, not just store values
# Fill in the blanks to print a message when creating the object
# Hint: Add a print statement inside __init__
# -------------------- Your code here ----------------------

class Agent:
    def __init__(self, name, model):
        self.name = name
        self.model = model
        print(f"Creating agent: {___}")

agent1 = Agent("Helper", "gpt-4")
agent2 = Agent("Writer", "gpt-3.5")

# %%
# Exercise: Default Values (Fill-in)
# Fill in the blanks to add default values for model and temperature
# Hint: Use parameter=default_value in the constructor
# -------------------- Your code here ----------------------

class Agent:
    def __init__(self, name, model=___, temperature=___):
        self.name = name
        self.model = model
        self.temperature = temperature

# Uses defaults
agent1 = Agent("Helper")
print(f"{agent1.name}: {agent1.model}, temp={agent1.temperature}")

# Overrides defaults
agent2 = Agent("Writer", model="gpt-3.5", temperature=0.9)
print(f"{agent2.name}: {agent2.model}, temp={agent2.temperature}")

# %%
# Exercise: Model with Defaults (Your Turn)
# Create a class called AIModel with a constructor
# Parameters: name (required), tokens (default=4000), cost (default=0.01)
# Store all three using self
# Create two objects:
# - model1 = AIModel("GPT-3.5") - uses defaults
# - model2 = AIModel("GPT-4", tokens=8000, cost=0.03) - overrides defaults
# Print both with all their attributes
# Hint: def __init__(self, name, tokens=4000, cost=0.01):
# -------------------- Your code here ----------------------



# %%
# Exercise: Agent Team Builder (Challenge)
# Create a class called Agent with constructor
# Parameters: name (required), role (default="assistant"), model (default="gpt-4")
# The constructor should:
# 1. Store all three attributes using self
# 2. Print "Created [role]: [name]" when the object is created
# 
# Create three agents:
# - Agent("Helper") - uses all defaults
# - Agent("Analyzer", role="data analyst") - overrides role
# - Agent("Coder", role="programmer", model="gpt-4-turbo") - overrides both
# 
# After creating all three, print each agent's full info
# Hint: Combine constructor, default values, and print statement inside __init__
# -------------------- Your code here ----------------------


