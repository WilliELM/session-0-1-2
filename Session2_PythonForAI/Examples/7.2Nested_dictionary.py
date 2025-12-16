#nested dictionary: A dictionary within a dictionary
#keep related data together and better structure for readability
#without nesting: messy and harder to read

# %%
# Simple dictionary (flat):
agent = {
    "name": "SensorBot", 
    "status": "active"
    }

# Nested dictionary (dictionary inside dictionary):
agent = {
    "name": "SensorBot",
    "status": "active",
    "settings": {
        "temperature_limit": 30,
        "check_interval": 60
    }
}

# Think of it like folders inside folders on your computer
# Main folder (agent) contains files (name, status) and another folder (settings)


# %%
# Example: Creating a Nested Dictionary
# An agent with configuration settings inside

agent = {
    "name": "AlarmBot",
    "status": "active",
    "config": {
        "volume": 80,
        "priority": 9,
        "auto_restart": True
    }
}

print(agent)

# Output:
# {'name': 'AlarmBot', 'status': 'active', 'config': {'volume': 80, 'priority': 9, 'auto_restart': True}}




# %%
# Example: Accessing Nested Dictionary Values
# Get information from inside the nested dictionary

agent = {
    "name": "SensorBot",
    "location": {
        "building": "Factory A",
        "floor": 2,
        "room": "Server Room"
    }
}

# Access nested values using two sets of brackets
agent_name = agent["name"]
building = agent["location"]["building"]
floor = agent["location"]["floor"]

print(f"Agent: {agent_name}")
print(f"Located in: {building}, Floor {floor}")

# Output:
# Agent: SensorBot
# Located in: Factory A, Floor 2



# %%
# Example: Modifying Nested Dictionary Values
# Update values inside the nested dictionary

agent = {
    "name": "ColumbusBot",
    "settings": {
        "interval": 60,
        "enabled": True
    }
}

print(f"Before: {agent['settings']}")

# Modify nested value
agent["settings"]["interval"] = 120
agent["settings"]["enabled"] = False

print(f"After: {agent['settings']}")

# Output:
# Before: {'interval': 60, 'enabled': True}
# After: {'interval': 120, 'enabled': False}



# %%
# Example: Multiple Nested Levels
# Store sensor readings with metadata

sensor_data = {
    "sensor_id": "TEMP-001",
    "readings": {
        "current": {
            "value": 28,
            "unit": "celsius",
            "timestamp": "14:30:00"
        },
        "average": {
            "value": 25,
            "unit": "celsius"
        }
    }
}

# Access deeply nested value
current_temp = sensor_data["readings"]["current"]["value"]
current_time = sensor_data["readings"]["current"]["timestamp"]

print(f"Current temperature: {current_temp}°C at {current_time}")

# Output:
# Current temperature: 28°C at 14:30:00



# %%
# Example: Loop Through Nested Dictionary
# Print all sensor information including nested data

sensor = {
    "id": "SENSOR-001",
    "type": "temperature",
    "config": {
        "min_value": 0,
        "max_value": 50,
        "alert_enabled": True
    }
}

# Print top-level info
print(f"Sensor ID: {sensor['id']}")
print(f"Type: {sensor['type']}")

# Loop through nested dictionary
print("Configuration:")
for key, value in sensor["config"].items():
    print(f"  {key}: {value}")

# Output:
# Sensor ID: SENSOR-001
# Type: temperature
# Configuration:
#   min_value: 0
#   max_value: 50
#   alert_enabled: True
# %%








message = {
    "role": "user",
    "content": "What is Python?",
    "metadata": {
        "timestamp": "2024-01-15 14:30",
        "user_id": "user_123",
        "language": "english"
    }
}

# Accessing nested values
print(message["role"])                      # user
print(message["metadata"]["timestamp"])     # 2024-01-15 14:30
print(message["metadata"]["user_id"])       # user_123


user = {
    "name": "Clara",
    "email": "clara@example.com",
    "preferences": {
        "language": "danish",
        "theme": "dark",
        "notifications": True
    },
    "subscription": {
        "plan": "premium",
        "expires": "2025-12-31"
    }
}

# Accessing nested values
print(user["name"])                           # Clara
print(user["preferences"]["language"])        # danish
print(user["subscription"]["plan"])           # premium


