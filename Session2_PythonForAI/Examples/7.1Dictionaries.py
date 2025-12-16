# Dictionary: key-value pairs. 
# Key-value pairs is a data structure that stores data as a collection of unique keys and their associated values. 

# For AI in Azure everything is being sent and received as dictionaries. Messages, Agents, responses


# %%
customer = {
    "name": "Clara",
    "age": 23,
    "email": "Clara.Stottrup@columbusglobal.com"
}

print(customer["name"])
print(f"Email: {customer["email"]}")     #notice f-string used for sentence
print(customer["age"])


# %%
#we can owerwrite
customer["age"] = 24
print("updated:",customer["age"])

# %%
#or we can add values
customer["phone_number"] = 123456789
print(customer["phone_number"])

print(customer.keys())      #prints all keys
print(customer.values())    #prints all values
print(customer.items())     #prints the key-value pairs



# %%
# Example: Check if Key Exists
# Check if certain information exists in the dictionary

agent = {
    "name": "ColumbusBot",
    "status": "active"
}

# Check if key exists
if "name" in agent:
    print(f"Agent name: {agent['name']}")

if "temperature" not in agent:
    print("No temperature data available")




# %%
# Example 5: Loop Through Dictionary
# Access all keys and values in a dictionary

sensor_readings = {
    "temperature": 28,
    "humidity": 65,
    "pressure": 1013
}

# Loop through keys and values
for key, value in sensor_readings.items():
    print(f"{key}: {value}")




# %%
#Pandas: pip install pandas
import pandas as pd
#High level manipulation tool
#Dataframe

dict = {
"country":["Brazil","Russia","India","China","South Africa"],       #strings as value in the key-value pairs 
"capital":["Brasilia","Moscow","New Delhi","Beijing","Pretoria"],
"area":[8.516, 17.10, 3.286, 9.597, 1.221],
"population":[200.4, 143.5, 1252, 1357, 52.98] }

brics = pd.DataFrame(dict)
print(brics)


# %%
