# %%
# Exercise: Break - Stop Early
# An agent checks events and stops when it finds "ALARM"
events = ["login", "file_access", "ALARM", "logout", "data_transfer"]

# Fill in the blank with the break keyword
# -------------------- Your code here ----------------------

for event in events:
    print(event)
    if event == "ALARM":
        print("Emergency! Stopping")
        ___




# %%
# Exercise: Break - Find Specific Agent
# Loop through agents and stop when you find "AlarmBot"
agents = ["SensorBot", "DataBot", "AlarmBot", "ReportBot"]

# Fill in the blanks
# -------------------- Your code here ----------------------

for agent in agents:
    print(f"Checking: {agent}")
    if agent == ___:
        print("Found AlarmBot!")
        ___



# %%
# Exercise: Else - Check Alarm Status
# Check if each alarm is active or inactive
alarm_statuses = [True, False, True, False]

# Fill in the blanks
# -------------------- Your code here ----------------------

for status in alarm_statuses:
    if status == True:
        print("Alarm ACTIVE")
    ___:
        print("Alarm INACTIVE")



# %%
# Exercise: Break - Stop at Index Position
# An agent processes tasks but stops after the 3rd one (index 2)
tasks = ["Scan sensors", "Check alarms", "Send report", "Update logs", "Backup data"]

# Fill in the blanks to stop after index 2
# -------------------- Your code here ----------------------

for ___, task in enumerate(tasks):
    print(f"Processing: {task}")
    if ___ == 2:
        print("Completed 3 tasks. Stopping")
        ___

# Expected output:
# Processing: Scan sensors
# Processing: Check alarms
# Processing: Send report
# Completed 3 tasks. Stopping



# %%
# Exercise: Else - Sort by Membership
# Separate agents into critical and normal based on critical_list
all_agents = ["DataBot", "AlarmBot", "SensorBot", "ReportBot"]
critical_list = ["AlarmBot", "SensorBot"]

# Fill in the blanks to sort agents
# -------------------- Your code here ----------------------

for agent in all_agents:
    if agent in ___:
        print(f"{agent} is CRITICAL")
    ___:
        print(f"{agent} is NORMAL")

# Expected output:
# DataBot is NORMAL
# AlarmBot is CRITICAL
# SensorBot is CRITICAL
# ReportBot is NORMAL
# %%
