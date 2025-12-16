#one of the variables we learned about was strings

"""strings are text and any sequence of letters, numbers, spaces or symbols
enclosed in quotes are strings"""
# here we have created some strings
city = 'Aarhus'
message = "hello, world!"
number = "123"  #this is text and not a number!

#we use triple quotes for multiple lines 
text = """This is
a multi-line 
string"""



#something that we will see used a lot is f-strings
#it's an easy way to put variables and expressions directly into strings
#we start by initiating our variables like we know
name = "agent"
role = "assistant"
task = "help with coding"


#then we make an f-string by placing an f before our quote
#and using {} to insert values 
# %%
your_name = "Clara"
age = 23

message = f"hello {your_name}, you are {age} years old"
print(message)

# %%
