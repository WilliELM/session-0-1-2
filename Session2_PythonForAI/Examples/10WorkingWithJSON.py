# =============================================================================
# WHAT IS JSON?
# =============================================================================
# JSON = JavaScript Object Notation
# 
# Why do we care about JSON?
# • AI agents send and receive data in JSON format
# • When you call an AI API (like Claude or ChatGPT), you get JSON back
# • Configuration files for agents are often JSON
# • It's the standard way computers share data
#
# JSON looks almost exactly like Python dictionaries!
# The main difference: JSON is stored as TEXT (a string)
# 
# JSON:     '{"name": "AgentBot", "status": "active"}'  (this is text/string)
# Python:   {"name": "AgentBot", "status": "active"}    (this is a dictionary)



# %%
# =============================================================================
# Example: JSON String vs Python Dictionary
# =============================================================================
# See the difference between JSON (text) and Python (dictionary)

import json

# This is a JSON string (notice the quotes around everything)
json_text = '{"agent_name": "SensorBot", "temperature": 25}'

# This is a Python dictionary (no outer quotes)
python_dict = {"agent_name": "SensorBot", "temperature": 25}

print("JSON string:")
print(json_text)
print(f"Type: {type(json_text)}")  # It's a string!

print("\nPython dictionary:")
print(python_dict)
print(f"Type: {type(python_dict)}")  # It's a dict!

# Output:
# JSON string:
# {"agent_name": "SensorBot", "temperature": 25}
# Type: <class 'str'>
#
# Python dictionary:
# {'agent_name': 'SensorBot', 'temperature': 25}
# Type: <class 'dict'>




# %%
# =============================================================================
# Example: Convert JSON to Python (json.loads)
# =============================================================================
# loads = "load string"
# Use this when you receive JSON from an AI API

import json

# You receive this JSON string from an AI API
json_response = '{"agent_name": "AlarmBot", "status": "active", "priority": 8}'

# Convert JSON string to Python dictionary
agent_data = json.loads(json_response)

# Now you can use it like a normal Python dictionary!
print(f"Agent: {agent_data['agent_name']}")
print(f"Status: {agent_data['status']}")
print(f"Priority: {agent_data['priority']}")

# Output:
# Agent: AlarmBot
# Status: active
# Priority: 8




# %%
# =============================================================================
# Example: Convert Python to JSON (json.dumps) , you're sending data
# =============================================================================
# dumps = "dump string"
# Use this when you need to send data to an AI API

import json

# You have a Python dictionary
agent_config = {
    "name": "DataBot",
    "model": "claude-3",
    "temperature": 0.7
}

# Convert to JSON string
json_string = json.dumps(agent_config)

print("Python dictionary:")
print(agent_config)

print("\nJSON string:")
print(json_string)

# Output:
# Python dictionary:
# {'name': 'DataBot', 'model': 'claude-3', 'temperature': 0.7}
#
# JSON string:
# {"name": "DataBot", "model": "claude-3", "temperature": 0.7}




# %%
# =============================================================================
# Example: JSON from AI API Response , you're receiving data, looks like example 2 but with nested dictionary
# =============================================================================
# This is similar to what you get when calling Claude or ChatGPT

import json

# This is what an AI API might return (as a JSON string)
api_response = '''
{
    "agent_name": "ChatAgent",
    "response": {
        "message": "Hello! How can I help you?",
        "confidence": 0.95
    },
    "tokens_used": 25
}
'''

# Convert to Python so we can use it
data = json.loads(api_response)

# Extract the information we need
agent_name = data["agent_name"]
message = data["response"]["message"]
tokens = data["tokens_used"]

print(f"Agent: {agent_name}")
print(f"Message: {message}")
print(f"Tokens used: {tokens}")

# Output:
# Agent: ChatAgent
# Message: Hello! How can I help you?
# Tokens used: 25
# %%
