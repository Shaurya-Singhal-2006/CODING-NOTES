from db import users , moreInfo

# update_one() VS replace_one()

# update_one()  --> Changes specific fields while keeping everything else.

users.update_one({"name":"isha"},{"$set":{"age":21}})

for user in users.find():
    print(user)

print()

users.replace_one({"name":"isha vijay"},{"name":"isha vijay" , "age":22, "course":"B.Tech CSE"})

for user in users.find():
    print(user)


# $set 

# Old document
#    ↓
# Change selected fields
#    ↓
# Keep everything else




# replace_one()

# Old document
#    ↓
# Throw away its fields
#    ↓
# Put the replacement document