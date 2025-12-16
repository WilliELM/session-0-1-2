# %%
# Exercise: Convert JSON to Python
# You received this JSON from an AI agent - convert it to Python

import json

json_data = '{"sensor_id": "TEMP-001", "reading": 28, "status": "active"}'

# Fill in the blank to convert JSON to Python dictionary
# -------------------- Your code here ----------------------

sensor = json._____(json_data)

print(sensor)
print(f"Sensor ID: {sensor['sensor_id']}")

# Expected output:
# {'sensor_id': 'TEMP-001', 'reading': 28, 'status': 'active'}
# Sensor ID: TEMP-001

# ⚠️ OBS! CONFUSING PART:
# In Python CODE you can use BOTH " and ' for strings (both work)
# But when Python PRINTS a dictionary, it chooses to show strings with ' (single quotes)
# JSON ALWAYS uses " (double quotes)



# %%
# Exercise: Convert Python to JSON
# You need to send this agent config to an API

import json

agent_config = {
    "name": "AlarmBot",
    "priority": 9,
    "enabled": True
}

# Fill in the blank to convert Python to JSON string
# -------------------- Your code here ----------------------

json_string = json._____(agent_config)

print(json_string)

# Expected output:
# {"name": "AlarmBot", "priority": 9, "enabled": true}

# ⚠️ OBS!
# When you print it, you see the CONTENT (no outer quotes '' shown), but its still a string!







# %%
# Exercise: Parse AI Response (read the AI response, convert and extract information)
# Extract information from an AI agent response

import json

# Response from AI agent (JSON)
api_response = '{"agent": "ChatBot", "message": "Temperature is 25C", "tokens": 15}'

# Fill in the blanks
# -------------------- Your code here ----------------------

# parse AI response (convert JSON to python dictionary)
response_data = json.loads(_____)

# extract the values you want
agent_name = response_data["_____"]
message = response_data["_____"]

print(f"Agent: {agent_name}")
print(f"Message: {message}")

# Expected output:
# Agent: ChatBot
# Message: Temperature is 25C






# %%
# Exercise: Build Agent Request
# Create a JSON request to send to an agent

import json

# Fill in the blanks to create the request
# -------------------- Your code here ----------------------

request = {
    "agent_type": "_____",
    "query": "Check sensor status",
    "max_tokens": _____
}

# convert the dictionary (Python) to string (JSON)
json_request = json._____(request, indent=2)

print(json_request)

# Expected output:
# {
#   "agent_type": "sensor_agent",
#   "query": "Check sensor status",
#   "max_tokens": 100
# }







# %%
# Exercise: Extract Nested JSON Data
# Get data from inside nested JSON

import json

json_response = '{"agent": {"name": "DataBot", "config": {"model": "claude-3", "temp": 0.7}}}'

# Fill in the blanks to extract nested data
# -------------------- Your code here ----------------------

data = json.loads(json_response)

agent_name = data["_____"]["_____"]
model = data["agent"]["_____"]["_____"]

print(f"Agent: {agent_name}")
print(f"Model: {model}")

# Expected output:
# Agent: DataBot
# Model: claude-3




