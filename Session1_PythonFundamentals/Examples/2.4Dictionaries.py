# Lists vs Dictionaries
# We learned that lists store items accessed by position (index)
# Dictionaries store key-value pairs, accessed by name (key)

# %%
# LIST - accessed by position number
fruits = ["apple", "banana", "orange"]
print(fruits[0])  # "apple" - first item
print(fruits[1])  # "banana" - second item

# You ask: "Give me item number 0"


# %%
# DICTIONARY - accessed by name (key)
agent = {"name": "SensorBot", "model": "gpt-4", "status": "active"}
print(agent["name"])    # "SensorBot"
print(agent["model"])   # "gpt-4"

# You ask: "Give me the value for 'name'"


# %%
# Analogy:
# List = numbered locker row (locker 0, locker 1, locker 2...)
# Dictionary = labeled filing cabinet (folder "name", folder "model", folder "status"...)


# %%
# When to use which:
# List: Multiple similar items (list of names, list of temperatures)
# Dictionary: One thing with multiple properties (one agent with name, model, status)

temperatures = [22, 25, 19, 30]           # List - multiple readings
sensor = {"id": "S001", "temp": 22}       # Dictionary - one sensor with properties


# %%
# Syntax difference:
# List uses [] square brackets
# Dictionary uses {} curly braces with "key": value pairs

my_list = ["item1", "item2", "item3"]
my_dict = {"key1": "value1", "key2": "value2"}


# %%
# You can have a list of dictionaries (very common in AI applications)
agents = [
    {"name": "SensorBot", "model": "gpt-4"},
    {"name": "AlarmBot", "model": "gpt-3.5"},
    {"name": "DataBot", "model": "gpt-4"}
]

# Access: first the list index, then the dictionary key
print(agents[0]["name"])  # "SensorBot"
print(agents[1]["model"]) # "gpt-3.5"


# %%
