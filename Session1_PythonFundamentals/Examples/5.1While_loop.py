#other than a for loop we also have a while loop
#While loop runs as long as a condition is True

# %%
count = 0
while count < 5:                    #runs from 0-4
    print(f"count is: {count}")
    count += 1                  #the same as count = count + 1



#you can also make a while loop with user input
#Keep asking until valid input
# %%
password = ""                       #an empty string
while password != "secret":         #the loop runs while the password is anything other than "secret"
    password = input("Enter password: ")
print("Access granted!")




# %%
