# We have different loop control statements

# Break - exit loop early
# Stop when you find something
# If an agent finds "ALARM", it stops the loop immediately

# %%
events = ["login", "data_access", "ALARM", "logout", "transfer"]

for event in events:
    print(f"Checking: {event}")
    if event == "ALARM":
        print("ALARM FOUND! Stopping check")
        break


# %%
# Else statement: if nothing above was true, do this instead
agents = [
    {"name": "fast-agent", "model": "gpt-3.5"},
    {"name": "smart-agent", "model": "gpt-4"},
    {"name": "helper", "model": "gpt-4"},
    {"name": "basic", "model": "gpt-3.5"}
]

print("Agent classifications:")
for agent in agents:
    if agent["model"] == "gpt-4":
        print(f"  {agent['name']}: Premium model")
    else:
        print(f"  {agent['name']}: Standard model")



# %%
