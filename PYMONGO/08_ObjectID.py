from db import users

# Every MongoDB document automatically gets a unique _id:

user = users.find_one({"name":"rohit"})
print(user["_id"])

print()

# find the object using Objectid lib
from bson import ObjectId

user_id = ObjectId("6a844b4aabefd4fe2224e1b5")
user = users.find_one({"_id":user_id})
print(user)

# users.find_one({"_id": "68a3f2c9e123456789abcdef"})
# this will not work



#                    UPDATE USING OBJECTID

users.update_one({"_id":ObjectId(user_id)},{"$set":{"age":35}})

print(users.find_one({"_id":ObjectId(user_id)}))


#  WE CAN DELETE THE DATA USING THE OBJECT ID AS WELL

# users.delete_one({"_id":ObjectId(user_id)})