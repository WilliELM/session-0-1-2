# Classes: A blueprint for creating objects
# A class is like a cookie cutter - you can make many cookies from it
# The class is the cutter, the objects are the cookies

# %%
# Creating a basic class
class Agent:
    pass            # Empty class for now

# Create an object from the class
my_agent = Agent()
print(my_agent)     # Shows it's an Agent object

# %%
# Adding attributes (properties) to objects
my_agent.name = "Claude"
my_agent.model = "gpt-4"

# Now my_agent.name and my_agent.model are strings
print(f"Agent: {my_agent.name}")
print(f"Model: {my_agent.model}")

# %%
# Creating multiple objects from the same class
# Each object is independent and has its own attributes

agent1 = Agent()
agent1.name = "Helper"
agent1.model = "gpt-4"

agent2 = Agent()
agent2.name = "Writer"  
agent2.model = "gpt-3.5"

# Each object stores its own data
print(f"Agent 1: {agent1.name}")
print(f"Agent 2: {agent2.name}")

# %%
# Another example - AI Models
class AIModel:
    pass

gpt4 = AIModel()
gpt4.name = "GPT-4"
gpt4.tokens = 8000

claude = AIModel()
claude.name = "Claude"
claude.tokens = 100000

print(f"{gpt4.name}: {gpt4.tokens} tokens")
print(f"{claude.name}: {claude.tokens} tokens")
# %%
