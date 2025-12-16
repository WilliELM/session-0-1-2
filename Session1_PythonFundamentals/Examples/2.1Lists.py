#In AI applications we constantly work with lists (messages, files, etc...).
#A list is a collection of items stored in order
#you can put multiple values in one variable
#lists use square [] brackets

# %%
#A list of numbers 
numbers = [1, 2, 3, 4]

#A list of strings
fruits = ["banana", "apple", "watermelon"]

#A list can contain different types as well
mixed = [1, "hello", 3.14, True]

#when we want to access an element in a list we use indexing
#index starts at 0!
print(fruits[0])    #this prints the first item in the list: banana
print(fruits[2])    #this prints the third item in the list: watermelon


# %%
#we can also use negative indexing, this starts from the end
print(fruits[-1])   #watermelon
print(fruits[-2])   #apple


# %%
