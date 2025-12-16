#now we see how to define our own function. You define a function with 'def' and a parameter

# %%
# Example: Basic Function (No Parameters, No Return)
# A function that prints a message

import time

def start_agent():
    print("Agent is starting...")
    time.sleep(3)
    print("Agent is ready")

# Call the function
start_agent()




# %%
# Example: Function with One Parameter (input)
# A function that greets a specific agent

def greet_agent(agent_name):
    print(f"Hello, {agent_name}!")

# Call the function with different names
greet_agent("SensorBot")
greet_agent("AlarmAgent")




# %%
# Example: Function with Multiple Parameters
# A function that checks temperature status

def check_temperature(agent_name, temperature):
    print(f"{agent_name} detected temperature: {temperature}°C")

# Call the function
check_temperature("SensorBot", 25)
check_temperature("MonitorAgent", 32)




# %%
# Example: Function with Return Value
# A function that calculates and returns a value

def convert_to_fahrenheit(celsius):
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit

# Call the function and save result
result = convert_to_fahrenheit(25)
print(f"25°C is {result}°F")



# %%
# Example: Function with Return and If Statement
# A function that checks if temperature is high

def is_temperature_high(temperature):
    if temperature > 30:
        return True
    else:
        return False

# Call the function
status1 = is_temperature_high(25)
status2 = is_temperature_high(35)

print(f"Temperature 25: {status1}")
print(f"Temperature 35: {status2}")




# %%
# Example: Function that Returns a String
# A function that categorizes agent priority

def get_priority_level(priority_number):
    if priority_number > 8:
        return "CRITICAL"
    elif priority_number > 5:
        return "MEDIUM"
    else:
        return "LOW"

# Call the function
level = get_priority_level(9)
print(f"Priority level: {level}")

# Output:
# Priority level: CRITICAL




# %%
# Example: Function with Default Parameter
# A function with a default value

def send_alert(message, priority="NORMAL"):
    print(f"[{priority}] {message}")

# Call with and without priority
send_alert("Temperature high")
send_alert("System failure", "CRITICAL")

# Output:
# [NORMAL] Temperature high
# [CRITICAL] System failure


# %%
