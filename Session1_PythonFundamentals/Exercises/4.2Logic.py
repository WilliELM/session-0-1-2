# %%
# Exercise: AND - Both Conditions True
# Check if agent is active AND has no errors
agent_status = "active"
has_errors = False

# Fill in the blank with AND
# -------------------- Your code here ----------------------

if agent_status == "active" ___ has_errors == False:
    print("Agent running normally")

# Expected output:
# Agent running normally



# %%
# Exercise: OR - At Least One True
# Check if agent needs attention (inactive OR has errors)
agent_status = "inactive"
has_errors = False

# Fill in the blank with OR
# -------------------- Your code here ----------------------

if agent_status == "inactive" ___ has_errors == True:
    print("Agent needs attention")

# Expected output:
# Agent needs attention



# %%
# Exercise: NOT - Invert Boolean
# Check if agent is NOT running
is_running = False

# Fill in the blank with NOT
# -------------------- Your code here ----------------------

if ___ is_running:
    print("Agent is stopped")

# Expected output:
# Agent is stopped



# %%
# Exercise: IN - Check List Membership
# Check if "AlarmBot" is in the active agents list
active_agents = ["SensorBot", "AlarmBot", "DataBot"]

# Fill in the blank with IN
# -------------------- Your code here ----------------------

if "AlarmBot" ___ active_agents:
    print("AlarmBot is active")

# Expected output:
# AlarmBot is active



# %%
# Exercise: NOT IN - Check Item Missing
# Check if "ReportBot" is NOT in the active agents
active_agents = ["SensorBot", "AlarmBot", "DataBot"]

# Fill in the blanks with NOT IN
# -------------------- Your code here ----------------------

if "ReportBot" ___ ___ active_agents:
    print("ReportBot is not active")

# Expected output:
# ReportBot is not active



# %%
# Exercise: AND with Multiple Conditions
# Check if temperature is high AND alarm is active
temperature = 35
alarm_active = True

# Fill in the blanks
# -------------------- Your code here ----------------------

if temperature ___ 30 ___ alarm_active == ___:
    print("High temperature with active alarm")

# Expected output:
# High temperature with active alarm



# %%
# Exercise: OR with Multiple Conditions
# Send alert if temperature is too high OR too low
temperature = 5

# Fill in the blanks
# -------------------- Your code here ----------------------

if temperature ___ 10 ___ temperature > 40:
    print("Temperature out of range!")

# Expected output:
# Temperature out of range!



# %%
# Exercise: NOT with Comparison
# Check if sensor value is NOT above threshold
sensor_value = 15
threshold = 20

# Fill in the blank with NOT
# -------------------- Your code here ----------------------

if ___ (sensor_value > threshold):
    print("Value is within safe range")

# Expected output:
# Value is within safe range



# %%
# Exercise: IN with Dictionary Keys
# Check if "model" key exists in agent configuration
agent_config = {"name": "SensorBot", "model": "claude-3", "status": "active"}

# Fill in the blank with IN
# -------------------- Your code here ----------------------

if "model" ___ agent_config:
    print(f"Agent uses: {agent_config['model']}")

# Expected output:
# Agent uses: claude-3


