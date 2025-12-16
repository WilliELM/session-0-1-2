# %%
# Exercise: Loop Through Agents and Sensors
# Each agent checks all sensors

agents = ["SensorBot", "AlarmBot"]
sensors = ["Temperature", "Humidity"]

# Fill in the blanks
# -------------------- Your code here ----------------------

for agent in _____:
    for _____ in sensors:
        print(f"{_____} checking {sensor}")

# Expected output:
# SensorBot checking Temperature
# SensorBot checking Humidity
# AlarmBot checking Temperature
# AlarmBot checking Humidity


# %%
# Exercise: Basic Nested Loop
# Print agent scans - 2 agents, each scanning 3 times

# Fill in the blanks
# -------------------- Your code here ----------------------

for agent_num in range(___):
    for scan_num in range(3):
        print(f"Agent {_____}, Scan {_____}")

# Expected output:
# Agent 0, Scan 0
# Agent 0, Scan 1
# Agent 0, Scan 2
# Agent 1, Scan 0
# Agent 1, Scan 1
# Agent 1, Scan 2





# Hard exercise, tip: use the example from 8Nested_loops.py
# %%
# Exercise: Agents with Multiple Tasks
# Loop through agents and their tasks

agents = [
    {
        "name": "DataBot",
        "tasks": ["collect", "process", "store"]
    },
    {
        "name": "MonitorBot",
        "tasks": ["scan", "alert"]
    }
]

# Fill in the blanks
# -------------------- Your code here ----------------------

for agent in agents:
    print(f"\n{agent['_____']}:")
    
    for task in agent["_____"]:
        print(f"  - {_____}")

# Expected output:
# DataBot:
#   - collect
#   - process
#   - store
#
# MonitorBot:
#   - scan
#   - alert
# %%


# If you need help, scroll to the bottom
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# Dont give up too fast, try again!
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# |
# %%

agents = [
    {
        "name": "DataBot",
        "tasks": ["collect", "process", "store"]
    },
    {
        "name": "MonitorBot",
        "tasks": ["scan", "alert"]
    }
]

# Fill in the blanks
# -------------------- Your code here ----------------------

for agent in agents:
    print(f"\n{agent['name']}:")
    
    for task in agent["tasks"]:
        print(f"  - {task}")

# %%
