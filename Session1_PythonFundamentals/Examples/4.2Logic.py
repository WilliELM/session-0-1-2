#Conditions: AND, OR, NOT

# %%
status = "completed"
has_errors = False

#AND - both has to be true
if status == "completed" and not has_errors:
    print("Success!")

# %%
#OR - at least one is true
status = "completed"
has_errors = True

if status != "completed" or has_errors:
    print("unsuccessfull")

# %%
# NOT - invert boolean
is_active = False
if not is_active:
    print("Agent is inactive")

# %%
# Check if something is in a list
available_models = ["gpt-4", "gpt-3.5", "claude-3"]

if "gpt-4" in available_models:
    print("GPT-4 is available")

if "gpt-5" not in available_models:
    print("GPT-5 is not available")

# %%
# Check if key exists in dictionary
agent = {"name": "helper", "model": "gpt-4"}

if "name" in agent:
    print(f"Agent name: {agent['name']}")

if "temperature" not in agent:
    print("No temperature set")
# %%
