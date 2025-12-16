import pandas as pd
#Dictionaries can contain numbers, text and even true/false


# %%
# Exercise: Create a Dictionary
# Create a dictionary with agent information

# Fill in the blanks
# -------------------- Your code here ----------------------

agent = {
    "name": "_____",
    "status": "active",
    "_____": 25
}

print(agent)

# Expected output example:
# {'name': 'SensorBot', 'status': 'active', 'temperature': 25}



# %%
# Exercise: Access Dictionary Values
# Get values from the dictionary

sensor = {
    "id": "SENSOR-001",
    "temperature": 28,
    "status": "online"
}

# Fill in the blanks
# -------------------- Your code here ----------------------

sensor_id = sensor["_____"]
sensor_temp = sensor["_____"]

print(f"Sensor ID: {sensor_id}")
print(f"Temperature: {sensor_temp}°C")

# Expected output:
# Sensor ID: SENSOR-001
# Temperature: 28°C




# %%
# Exercise: Add and Modify Values
# Update the agent dictionary

agent = {
    "name": "AlarmBot",
    "status": "active"
}

# Fill in the blanks
# -------------------- Your code here ----------------------

# Add new key-value pair for priority
agent["_____"] = 9

# Modify existing value to inactive
agent["status"] = "_____"

print(agent)

# Expected output:
# {'name': 'AlarmBot', 'status': 'inactive', 'priority': 9}





# %%
# Exercise: Check if Key Exists
# Check if certain keys exist in the dictionary

agent = {
    "name": "DataBot",
    "status": "active"
}

# Fill in the blanks
# -------------------- Your code here ----------------------

if "name" ___ agent:
    print(f"Agent: {agent['name']}")

if "temperature" not ___ agent:
    print("No temperature data")

# Expected output:
# Agent: DataBot
# No temperature data





# Exercise:
# Try: Change the content to "Hi, how are you?"
# Try: Change the timestamp to "10:15"
# Try: Change active to False
# Try: Print the updated message
# %%
message = {
    "role": "user",
    "content": "Hello",
    "timestamp": "10:00",
    "active": True
}

print(message)


# %%
#Overwrite, put in one of the keys and a new value
message["___"] = ___
print(message)


# %%
dict = {
"country":["Brazil","Russia","India","China","South Africa"],
"capital":["Brasilia","Moscow","New Delhi","Beijing","Pretoria"],
"area":[8.516, 17.10, 3.286, 9.597, 1.221],
"population":[200.4, 143.5, 1252, 1357, 52.98] }

brics = pd.DataFrame(dict)
print(brics)

# %%
#Try: change the index names for example:
#brics.index = ["BR","RU","IN","CH","SA"]
print(brics)

# %%
#print a column
print(brics[["country"]])
#try for a different column
...

# %%
#print a row (__ & __)
print(brics[__:__])