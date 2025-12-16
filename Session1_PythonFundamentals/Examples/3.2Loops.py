# Another great way to use loops is looping through a list

# %%
roles = ["user", "assistant", "system", "function", "tool"]

for role in roles:
    print(role)




# %%
#you can name it what you want
for apple in roles:
    print(apple)




# %%
#we can get both the index and the value
for index, role in enumerate(roles):
    print(f"{index}: {role}")




# %%
#or starting from 1 instead of 0
for index, role in enumerate(roles, start=1):
    print(f"{index}: {role}")



# %%
