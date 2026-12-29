from db import users

#                                    FUNCTIONS

# 1. count_documents --> counts the no. of documents in the user collection

count = users.count_documents({})
print(count)

# we can also count filter one 
count = users.count_documents({"age":{"$gt":20}})
print(count)


print()


# 2. distinct --> It gives you the unique values of a particular field.

age = users.distinct("age")
print(age)  