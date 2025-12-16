# %%
# Exercise: Equal To (==)
# Check if an agent status is "active"
agent_status = "active"

# Fill in the blank with ==
# -------------------- Your code here ----------------------

if agent_status ___ "active":
    print("Agent is running")

# Expected output:
# Agent is running



# %%
# Exercise: Greater Than (>)
# Check if temperature is high (above 25)
temperature = 30

# Fill in the blank with >
# -------------------- Your code here ----------------------

if temperature ___ 25:
    print("High temperature detected")

# Expected output:
# High temperature detected



# %%
# Exercise: Less Than (<)
# Check if sensor reading is low (below 10)
sensor_reading = 5

# Fill in the blank with <
# -------------------- Your code here ----------------------

if sensor_reading ___ 10:
    print("Low reading detected")

# Expected output:
# Low reading detected




# %%
# Exercise: Greater Than or Equal (>=)
# Check if task count is at or above capacity (50)
task_count = 50

# Fill in the blank with >=
# -------------------- Your code here ----------------------

if task_count ___ 50:
    print("At capacity")

# Expected output:
# At capacity



# %%
# Exercise: Less Than or Equal (<=)
# Check if battery level is low (20 or below)
battery_level = 15

# Fill in the blank with <=
# -------------------- Your code here ----------------------

if battery_level ___ 20:
    print("Battery low")

# Expected output:
# Battery low



# %%
# Exercise: Not Equal (!=)
# Check if agent is NOT offline
agent_mode = "active"

# Fill in the blank with !=
# -------------------- Your code here ----------------------

if agent_mode ___ "offline":
    print("Agent is available")

# Expected output:
# Agent is available



# %%
# Exercise: If-Elif-Else - Status Check
# Check run status: queued, running, or completed
run_status = "running"

# Fill in the blanks
# -------------------- Your code here ----------------------

if run_status == "queued":
    print("Waiting to start")
___ run_status == "running":
    print("Currently running")
___:
    print("Completed")

# Expected output:
# Currently running



# %%
# Exercise: Temperature Categories
# Categorize temperature: low (below 20), normal (20-30), high (above 30)
temperature = 25

# Fill in the blanks
# -------------------- Your code here ----------------------

if temperature ___ 20:
    print("Low temperature")
elif temperature ___ 30:
    print("Normal temperature")
else:
    print("High temperature")

# Expected output:
# Normal temperature



# %%
# Exercise: Priority Levels
# Check task priority: critical (above 8), medium (5-8), low (below 5)
task_priority = 9

# Fill in the blanks
# -------------------- Your code here ----------------------

if task_priority ___ 8:
    print("CRITICAL priority")
___ task_priority >= ___:
    print("MEDIUM priority")
___:
    print("LOW priority")

# Expected output:
# CRITICAL priority



# %%
# Exercise: Agent Type Check
# Check if agent type is sensor, alarm, or other
agent_type = "alarm"

# Fill in the blanks
# -------------------- Your code here ----------------------

if agent_type ___ "sensor":
    print("Sensor agent detected")
elif agent_type == ___:
    print("Alarm agent detected")
else:
    print("Other agent type")

# Expected output:
# Alarm agent detected




# %%
# Exercise: Sensor Reading Validation
# Check if reading is valid (between 0 and 100)
sensor_value = 150

# Fill in the blanks to check if value is too high or too low
# -------------------- Your code here ----------------------

if sensor_value ___ 0:
    print("Value too low")
elif sensor_value ___ 100:
    print("Value too high")
else:
    print("Value is valid")

# Expected output:
# Value too high



# %%
# Exercise: Complete Status Check
# Check agent status with multiple conditions
agent_status = "error"
# Fill in ALL the blanks
# -------------------- Your code here ----------------------

if agent_status ___ "active":
    print("Agent running normally")
___ agent_status == ___:
    print("Agent is paused")
___ agent_status == "error":
    print("Agent has an error")
___:
    print("Unknown status")

# Expected output:
# Agent has an error
# %%
