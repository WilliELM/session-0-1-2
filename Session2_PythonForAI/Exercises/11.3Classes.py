# %%
# Exercise: Basic Method (Fill-in)
# Fill in the blanks to create a method that prints the agent's name
# Hint: def method_name(self): then use self.name
# -------------------- Your code here ----------------------

class Agent:
    def __init__(self, name):
        self.name = name
    
    def ___(self):
        print(f"Agent name: {self.___}")

agent = Agent("Helper")
agent.greet()

# %%
# Exercise: Model Info Method (Your Turn)
# Create a class called Model with constructor that takes name and tokens
# Add a method called show_info that prints: "[name] has [tokens] tokens"
# Create an object and call the method
# Hint: def show_info(self): then print using self.name and self.tokens
# -------------------- Your code here ----------------------

class Model:
    def __init__(self, name, tokens):
        self.name = name
        self.tokens = tokens
    # Implement the method here
    

Copilot = Model("Copilot", 1500)
Copilot.show_info() # This is the method you have to implement in the class

# %%
# Exercise: Method with Return (Fill-in)
# Fill in the blanks to create a method that calculates and returns a value
# Hint: Use self.attribute to access the object's data, then return the result
# -------------------- Your code here ----------------------

class Agent:
    def __init__(self, tokens):
        self.tokens = tokens
    
    def calculate_cost(self):
        cost = self.___ * 0.01
        return ___

agent = Agent(500)
cost = agent.calculate_cost()
print(f"Cost: ${cost}")

# %%
# Exercise: Temperature Calculator (Your Turn)
# Create a class called Model with constructor that takes name and temperature
# Add a method called get_scaled_temp that returns temperature * 100
# Create a model with temperature 0.7 and print the scaled temperature
# Hint: Method should return self.temperature * 100
# -------------------- Your code here ----------------------




# %%
# Exercise: Method with Parameters (Fill-in)
# Fill in the blanks to create a method that takes a parameter
# Hint: def method_name(self, parameter): then use the parameter in the method
# -------------------- Your code here ----------------------

class Agent:
    def __init__(self, name):
        self.name = name
        self.tasks = []
    
    def add_task(self, ___):
        self.___.append(task)
        print(f"{self.name} added task: {___}")

agent = Agent("Helper")
agent.add_task("Analyze data")
agent.add_task("Write report")

# %%
# Exercise: Message Manager (Your Turn)
# Create a class called ChatAgent with constructor that takes name
# Initialize an empty list called self.messages in the constructor
# Add a method called send_message that takes a message parameter
# The method should append the message to self.messages and print it
# Add another method called get_count that returns the number of messages
# Create an agent, send 3 messages, then print the count
# Hint: Two methods - one with parameter (send_message), one without (get_count)
# -------------------- Your code here ----------------------




# %%
# Exercise: Multiple Methods (Fill-in)
# Fill in the blanks to make two methods work together
# Hint: One method modifies an attribute, another method uses it
# -------------------- Your code here ----------------------

class TokenManager:
    def __init__(self, max_tokens):
        self.max_tokens = max_tokens
        self.used_tokens = 0
    
    def use(self, amount):
        self.___ += amount
    
    def get_remaining(self):
        return self.___ - self.___

manager = TokenManager(1000)
manager.use(300)
manager.use(200)
print(f"Remaining: {manager.get_remaining()}")

# %%
# Exercise: Agent Task Manager (Challenge)
# Create a class called TaskAgent with constructor that takes name and max_tasks
# Initialize self.completed_tasks = 0 in the constructor
# Add these methods:
# 1. complete_task() - adds 1 to completed_tasks, prints "Task completed!"
# 2. get_completed() - returns completed_tasks
# 3. get_remaining() - returns max_tasks - completed_tasks
# 4. is_full() - returns True if completed_tasks equals max_tasks, False otherwise
# 
# Create an agent with max_tasks=5
# Complete 3 tasks
# Print completed count, remaining count, and whether the agent is full
# Hint: Four methods working together, using self.completed_tasks and self.max_tasks
# -------------------- Your code here ----------------------