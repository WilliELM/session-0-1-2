# Constructors: Setting up objects automatically
# Instead of adding attributes one by one, use __init__ to set them up when creating the object
# __init__ is called automatically when you create an object

# %%
# WITHOUT constructor - tedious way
class Agent:
    pass

agent1 = Agent()
agent1.name = "Helper"      # Manual setup
agent1.model = "gpt-4"      # Manual setup

print(f"{agent1.name} uses {agent1.model}")

# %%
# WITH constructor - automatic setup
class Agent:
    def __init__(self, name, model):
        self.name = name        # Store name in THIS object
        self.model = model      # Store model in THIS object

# Create agent - constructor runs automatically
agent2 = Agent("Writer", "gpt-3.5")

print(f"{agent2.name} uses {agent2.model}")

# %%
# What is "self"?
# self refers to the object being created
# self.name means "THIS object's name"
# self.model means "THIS object's model"

class Agent:
    def __init__(self, name, model):
        self.name = name        # THIS agent's name
        self.model = model      # THIS agent's model
        print(f"Creating agent: {self.name}")

# Each object gets its own attributes
agent1 = Agent("Helper", "gpt-4")
agent2 = Agent("Writer", "gpt-3.5")

print(f"\nAgent 1 name: {agent1.name}")
print(f"Agent 2 name: {agent2.name}")

# %%
# Constructor with default values
class Agent:
    def __init__(self, name, model="gpt-4", temperature=0.7):
        self.name = name
        self.model = model
        self.temperature = temperature

# Use defaults, by not explicitly providing them
agent1 = Agent("Helper")
print(f"{agent1.name}: {agent1.model}, temp={agent1.temperature}")

# Override defaults
agent2 = Agent("Writer", model="gpt-3.5", temperature=0.9)
print(f"{agent2.name}: {agent2.model}, temp={agent2.temperature}")