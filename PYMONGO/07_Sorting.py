from db import users
#                           SORTING 

# 1. ASCENDING 1

for user in users.find().sort("age",1):
    print(user)


print()


# 2. DECENDING -1

for user in users.find().sort("age",-1):
    print(user)

print()





# LIMITING 
# Suppose you have 100 users but only want the first 5.

for user in users.find().limit(3):
    print(user)

print()

for user in users.find({"age":{"$gt":20}},{"_id":0, "course":0}).sort("age",-1).limit(2):
    print(user)