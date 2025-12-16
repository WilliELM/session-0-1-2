#Logic operators: 
#less than <
#less than or equal: <=
#greater than: >
#greater than or equal: >=
#equal: ==
#not equal to !=

# %%
#we use conditional statements: if, else, elif make decisions
run_status = "completed"                

if run_status == "completed":
    print("Run finished successfully")

# %%
#we can add an else statement
if run_status == "completed":       #change run_status and see what it prints
    print("Run finished successfully")
else:
    print("unknown status")

# %%
#we can also use an elif statement
run_status = "completed"                    # show with "queued" and "in_progress" as well

if run_status == "queued":
    print("Run is waiting to start")
elif run_status == "in_progress":
    print("Run is currently running")
elif run_status == "completed":
    print("Run finished successfully")
else:
    print("Unknown status")
# %%
