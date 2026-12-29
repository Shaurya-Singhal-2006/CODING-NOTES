from db import moreInfo

user = moreInfo.find_one({"address.city":"Dehradun"})
print(user)

print()


# MongoDB documents can also contain arrays.
user = moreInfo.find_one({"skills": ["Python", "MongoDB", "React", "flask"]})
print(user)




# 1. $push  --> we can add that to the array 

# moreInfo.update_one({"name":"Shaurya"},{"$push":{"skills":"flask"}})

print()


# 2. $pull --> if we want to remove some info

moreInfo.update_one({"name":"Shaurya"},{"$pull":{"skills":"flask"}})


# 3. $addToSet --> This is useful when you don't want duplicate values.
moreInfo.update_one({"name":"Rahul"},{"$addToSet":{"skills":"flask"}})

print(moreInfo.find_one({"name":"Rahul"}))