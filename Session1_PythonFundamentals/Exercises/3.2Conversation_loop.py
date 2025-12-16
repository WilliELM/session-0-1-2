# %%
# Exercise: Loop Through Agent Names
# We have a list of agent names
agent_names = ["ClaudeBot", "SensorAgent", "AlarmBot"]

# Loop through agent_names and print each agent
# Hint: for agent in agent_names:
# -------------------- Your code here ----------------------



# Expected output:
# ClaudeBot
# SensorAgent
# AlarmBot



#we make a string of messages
#put in the messages:
#Hi there!
#Hello! How can I help?
#Tell me about Python
#Python is a programming language...

# %%
messages = [
    {"role": "user", "content": "___"},
    {"role": "assistant", "content": "___"},
    {"role": "user", "content": "___"},
    {"role": "assistant", "content": "___"}
]

#print the conversation
for message in messages:
    print(f"{message["role"]}: {message["content"]}")




# %%
#try with an if statement
print("user messages:")
for message in messages:
    if message["role"] == "user":
        print(message["content"])



