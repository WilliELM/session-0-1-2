
# %%
from datetime import datetime
import random

#introduction to libraries
#example of a custom function for an agent
def fetch_current_datetime():
    """Get the current date and time"""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

result = fetch_current_datetime()
print(result)
# %%

# %%
# Example 2: Custom function for agent - Generate random sensor ID
def generate_sensor_id():
    """Generate a random sensor ID number"""
    sensor_number = random.randint(1000, 9999)
    return f"SENSOR-{sensor_number}"

sensor_id = generate_sensor_id()
print(f"New sensor created: {sensor_id}")

# Output example:
# New sensor created: SENSOR-7342


# %%
