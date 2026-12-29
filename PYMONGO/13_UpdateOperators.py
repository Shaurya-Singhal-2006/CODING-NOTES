from db import users , moreInfo

# 1. $set --> change / orr add value

users.update_one({"name":"isha vijay"},{"$set":{"age":21}})

for user in users.find():
    print(user)

print()




# 2. $inc --> increase/decrease a number

# to increase   
users.update_one({"name":"shaurya singhal"},{"$inc":{"age":1}})

for user in users.find():
    print(user)

print()
# to decrease 

users.update_one({"name":"shaurya singhal"},{"$inc":{"age":-1}})

for user in users.find():
    print(user)

print()

# likes
# views
# points
# balance
# attempts




# 3. $unset --> remove a field 

users.update_one({"name":"rohit"},{"$unset":{"network":""}})
# this will remove the network field 



# 4. $push --> add to an array 
moreInfo.update_one({"name":"Rahul"},{"$push":{"network":"airtel"}})



# 5. $pull --> remove from an array
moreInfo.update_one({"name":"Rahul"},{"$pull":{"skills":"C"}})



# 6. $addToSet --> add without duplicates
moreInfo.update_one({"name":"Rahul"},{"$addToSet":{"skills":"Python"}})