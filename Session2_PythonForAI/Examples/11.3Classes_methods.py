# Methods: Functions inside a class
# A method is just a function that belongs to a class
# Methods can use the object's attributes with "self"

# %%
# Basic method
class Agent:
    def __init__(self, name, model):
        self.name = name
        self.model = model
    # This is called a method
    def introduce(self):
        print(f"I am {self.name} using {self.model}")

# Create agent and call its method
agent = Agent("Helper", "gpt-4")
agent.introduce()       # Calls the method

# %%
# Method that uses attributes
class Agent:
    def __init__(self, name, tokens):
        self.name = name
        self.tokens = tokens
    
    def calculate_cost(self):
        cost = self.tokens * 0.01
        return cost

agent = Agent("Writer", 1000)
cost = agent.calculate_cost()
print(f"{agent.name} cost: ${cost}")

# %%
# Method with parameters
class Agent:
    def __init__(self, name):
        self.name = name
        self.messages = []
    
    def add_message(self, message):
        self.messages.append(message)
        print(f"{self.name} received: {message}")
    
    def get_message_count(self):
        return len(self.messages)

agent = Agent("ChatBot")
agent.add_message("Hello")
agent.add_message("How are you?")
print(f"Total messages: {agent.get_message_count()}")

# %%
# Multiple methods working together
class Agent:
    def __init__(self, name, max_tokens):
        self.name = name
        self.max_tokens = max_tokens
        self.used_tokens = 0
    
    def use_tokens(self, amount):
        self.used_tokens += amount
        print(f"Used {amount} tokens")
    
    def get_remaining(self):
        return self.max_tokens - self.used_tokens

agent = Agent("Helper", 1000)
agent.use_tokens(200)
agent.use_tokens(150)
print(f"Remaining: {agent.get_remaining()} tokens")