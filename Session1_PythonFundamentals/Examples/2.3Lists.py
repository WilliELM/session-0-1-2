#when modifying a list we have different functions/ways to do so
# %%
#make a list with ... elements
roles = ["user", "assistant"]
print(roles)


# %%
#if we want to add an element to the END
roles.append("system")
print(roles)


# %%
#if we want to add more than one at a time
roles.extend(["function", "tool"])
print(roles)


# %%
#if we want to remove an element
roles.remove("system")
print(roles)


# %%
#the last modification printed: ['user', 'assistant', 'function', 'tool']
#we can also change an item with
roles[1] = "system"
print(roles)


# %%
