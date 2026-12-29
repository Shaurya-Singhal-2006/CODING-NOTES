from db import moreInfo , users

# moreInfo.update_one({"name":"Rahul"},{"$set":{"projects": [
#     {
#         "name": "Health App",
#         "technology": "Python",
#         "year": 2026
#     },
#     {
#         "name": "Portfolio",
#         "technology": "React",
#         "year": 2026
#     }
# ]}})

print(moreInfo.find_one({"projects.technology":"Python"}))
print()




# 1. $elemMAtch --> Find an element inside this array that satisfies all these conditions.

user = moreInfo.find_one({"projects":{"$elemMatch":{"technology":"Python","year":2026}}})
print(user)






# 2. upsert --> Update if the document exists; otherwise insert a new document

users.update_one({"name":"rohit"},{"$set":{"age":34}},upsert=True)

for user in users.find():
    print(user)

# this updates the alrady existing document

users.update_one({"name":"isha"},{"$set":{"age":20,"course":"B.Tech CSE"}},upsert=True)

print()

for user in users.find():
    print(user)
