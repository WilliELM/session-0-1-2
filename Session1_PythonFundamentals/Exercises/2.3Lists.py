# %%
# Exercise: Adding One Capability (Fill-in)
# We have an agent with basic capabilities. Let's add one more!
# Fill in the blanks to add "text_generation" to the capabilities list
# Hint: Use the method that adds ONE element to the END of a list
# -------------------- Your code here ----------------------

capabilities = ["data_analysis", "image_recognition"]
print("Before:", capabilities)

capabilities.___("text_generation")
print("After:", capabilities)

# %%
# Exercise: Adding One Model (Your Turn)
# Create a list called 'ai_models' with these models: "GPT-4", "Claude"
# Then add "Gemini" to the end of the list using the appropriate method
# Print the list before and after to see the change
# Hint: Use the method that adds one item to the end
# -------------------- Your code here ----------------------



# %%
# Exercise: Adding Multiple Capabilities (Fill-in)
# Our agent needs several new capabilities at once!
# Fill in the blanks to add both "code_generation" and "translation" at the same time
# Hint: Use the method that adds MULTIPLE elements at once
# -------------------- Your code here ----------------------

capabilities = ["data_analysis", "summarization"]
print("Before:", capabilities)

capabilities.___(["code_generation", "translation"])
print("After:", capabilities)

# %%
# Exercise: Adding Multiple Models (Your Turn)
# Create a list called 'deployed_models' with: "ChatGPT", "Claude"
# Then add both "Copilot" and "Gemini" at the same time using the appropriate method
# Print before and after to verify
# Hint: Use the method that can add more than one element
# -------------------- Your code here ----------------------



# %%
# Exercise: Removing a Capability (Fill-in)
# An agent capability is being deprecated. Let's remove it!
# Fill in the blanks to remove "outdated_feature" from the list
# Hint: Use the method that removes a specific element by its value
# -------------------- Your code here ----------------------

capabilities = ["summarization", "outdated_feature", "data_analysis", "translation"]
print("Before:", capabilities)

capabilities.___("outdated_feature")
print("After:", capabilities)

# %%
# Exercise: Removing a Model (Your Turn)
# Create a list called 'ai_models' with: "GPT-3", "Claude", "GPT-4", "Gemini"
# The system is retiring "GPT-3", so remove it from the list
# Print before and after to see the change
# Hint: Use the method that removes an element by specifying what to remove
# -------------------- Your code here ----------------------



# %%
# Exercise: Updating a Capability (Fill-in)
# We need to update an agent's capability to a newer version
# Fill in the blanks to change the SECOND capability from "basic_search" to "advanced_search"
# Hint: Use indexing to access and change a specific position
# -------------------- Your code here ----------------------

capabilities = ["data_analysis", "basic_search", "summarization"]
print("Before:", capabilities)

capabilities[___] = ___
print("After:", capabilities)

# %%
# Exercise: Updating a Model (Your Turn)
# Create a list called 'ai_models' with: "GPT-3.5", "Claude-2", "Gemini-1.0"
# Update the FIRST model from "GPT-3.5" to "GPT-4"
# Print before and after to verify the change
# Hint: Use index position to change a specific element
# -------------------- Your code here ----------------------



# %%
# Exercise: Multiple Changes (Fill-in)
# Let's make several changes to our agent's capabilities!
# Fill in the blanks to:
# 1. Add "sentiment_analysis" to the end
# 2. Remove "legacy_feature"
# 3. Change the first capability to "advanced_data_analysis"
# -------------------- Your code here ----------------------

capabilities = ["data_analysis", "legacy_feature", "translation"]
print("Starting capabilities:", capabilities)

# Add one capability
capabilities.___(___)

# Remove the legacy feature
capabilities.___(___)

# Update the first capability
capabilities[___] = ___

print("Final capabilities:", capabilities)

# %%
# Exercise: Building an AI System (Your Turn)
# Create a list called 'ai_system' with these models: "ChatGPT", "old_model"
# Then perform these operations IN ORDER:
# 1. Add "Claude" to the end
# 2. Add both "Gemini" and "Copilot" at the same time
# 3. Remove "old_model"
# 4. Change the first model to "ChatGPT-4"
# Print the list after EACH change to see the progression
# Hint: Use all the methods you've learned - one for each operation
# -------------------- Your code here ----------------------



# %%
# Exercise: Agent Task Manager (Challenge)
# Create a list called 'agent_tasks' with: "monitor", "outdated_task", "analyze"
# Perform these operations:
# 1. Add "report" to the end
# 2. Add both "backup" and "optimize" at once
# 3. Remove "outdated_task"
# 4. Update the second task (index 1) to "deep_analyze"
# Print only the FINAL result
# Hint: Think about the order - what will be at index 1 after removing "outdated_task"?
# -------------------- Your code here ----------------------


