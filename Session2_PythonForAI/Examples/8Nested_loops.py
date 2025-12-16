#nested loop: a loop inside a loop

# %%
# Loop through multiple lists
users = ["Alice", "Bob", "Charlie"]
roles = ["admin", "user"]

# For each user, print each role
for user in users:
    for role in roles:
        print(f"{user} - {role}")


# %%
# Multiple agents, each with multiple tools
# This is a LIST of DICTIONARIES, where each dictionary contains a LIST
agents = [              # Outer structure: list
    {                   # First dictionary in the list
        "name": "helper",
        "tools": ["search", "calculator"]           # List inside dictionary (nested)
    },
    {                   # Second dictionary in the list
        "name": "writer",
        "tools": ["grammar_check", "translate", "summarize"]
    },
    {                   # Third dictionary in the list
        "name": "coder",
        "tools": ["code_review", "debug"]
    }
]

# Outer loop: go through each agent dictionary in the agents list
for agent in agents:
    # agent is now ONE dictionary, e.g., {"name": "helper", "tools": ["search", "calculator"]}
    
    print(f"\nAgent: {agent['name']}")          # Access the "name" value from the dictionary
    print("Tools:")
    
    # Inner loop: go through each tool in the "tools" list for this specific agent
    # agent["tools"] gets the list of tools for the current agent
    for tool in agent["tools"]:
        print(f"  - {tool}")


# How the loops work together:
# 1. Outer loop runs 3 times (3 agents)
# 2. For EACH agent, inner loop runs multiple times (depends on number of tools)
