from db import users
# Tell MongoDB which fields you want returned.



# INCLUDE 1

for user in users.find({},{"name": 1, "age":1}):
    print(user)

# 1 means --> Include this field.

print()

# EXCLUDE 0

for user in users.find({},{"age":0 ,"course":0,"_id":0}):
    print(user)

# "_id":0 --> to dont show the id 