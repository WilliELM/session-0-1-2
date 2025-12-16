# %%
# Exercise: Create a Nested Dictionary
# Create an agent with configuration settings inside

# Fill in the blanks
# -------------------- Your code here ----------------------

agent = {
    "name": "AlarmBot",
    "status": "active",
    "_____": {
        "volume": 80,
        "priority": 9
    }
}

print(agent)

# Expected output:
# {'name': 'AlarmBot', 'status': 'active', '___': {'volume': 80, 'priority': 9}}




# %%
# Exercise: Access Nested Dictionary Values
# Get values from inside the nested dictionary

sensor = {
    "id": "SENSOR-001",
    "location": {
        "building": "Factory A",
        "floor": 3
    }
}

# Fill in the blanks to access values/nested values: id, building, floor
# -------------------- Your code here ----------------------

sensor_id = sensor["_____"]
building = sensor["_____"]["_____"]
floor = sensor["location"]["_____"]

print(f"Sensor: {sensor_id}")
print(f"Location: {building}, Floor {floor}")

# Expected output:
# Sensor: SENSOR-001
# Location: Factory A, Floor 3




# %%
# Exercise: Modify Nested Dictionary Values
# Change values inside the nested dictionary

agent = {
    "name": "DataBot",
    "settings": {
        "interval": 60,
        "enabled": True
    }
}

# Fill in the blanks to modify nested values
# -------------------- Your code here ----------------------

# Change interval to 120
agent["_____"]["interval"] = _____

# Change enabled to False
agent["settings"]["_____"] = _____

print(agent["settings"])

# Expected output:
# {'interval': 120, 'enabled': False}




# %%
# Exercise: Access Deeply Nested Values
# Get values from multiple levels deep

sensor_data = {
    "sensor_id": "TEMP-001",
    "readings": {
        "current": {
            "value": 28,
            "unit": "celsius"
        }
    }
}

# Fill in the blanks to access the temperature value
# -------------------- Your code here ----------------------

temp_value = sensor_data["_____"]["_____"]["_____"]
temp_unit = sensor_data["readings"]["current"]["_____"]

print(f"Temperature: {temp_value}°{temp_unit}")

# Expected output:
# Temperature: 28°celsius



# %%
# Exercise: Loop Through Nested Dictionary
# Print configuration settings from nested dictionary

agent = {
    "name": "MonitorBot",
    "config": {
        "check_interval": 30,
        "max_retries": 3,
        "timeout": 60
    }
}

# Fill in the blanks to loop through config
# -------------------- Your code here ----------------------

print(f"Agent: {agent['name']}")
print("Configuration:")

for key, _____ in agent["_____"].items():
    print(f"  {_____}: {_____}")

# Expected output:
# Agent: MonitorBot
# Configuration:
#   check_interval: 30
#   max_retries: 3
#   timeout: 60
# %%