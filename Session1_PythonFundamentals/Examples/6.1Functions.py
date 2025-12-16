
#we have already used some functions and called them

# %%
#make a list with ... elements
roles = ["user", "assistant"]
print(roles)



# %%
#if we want to add an element to the END, use .append
roles.append("system")
print(roles)


# %%
#if we want to add more than one at a time
roles.extend(["function", "tool"])
print(roles)


# %%
#if we want to remove an element, use .remove
roles.remove("system")
print(roles)



# %%
