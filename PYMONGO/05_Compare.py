from db import users


# 1. GREATER THAN $gt

for user in users.find({"age":{"$gt":25}}):
    print(user)

print()

# 2. LESS THAN $lt

for user in users.find({"age":{"$lt":25}}):
    print(user)

print()

# 3. GREATER THAN EQUAL TO $gte

for user in users.find({"age":{"$gte":25}}):
    print(user)

print()

# 4. LESS THAN EQUAL TO $lte

for user in users.find({"age":{"$lte":25}}):
    print(user)


print()



#                                     OTHERS 

# IN --> MATCH ANY VALUE FROM THE LIST 

for user in users.find({"age":{"$in":[20,40,34]}}):
    print(user)

print()

# 2. $or --> means atleast one condition must be true
# If either one is true, the document is returned.

for user in users.find({"$or":[{"name":"rohit"},{"age":20}]}):
    print(user)
    # return rohit and shaurya 

print()

# 3. $and --> means all condition must be true 

for user in users.find({"$and":[{"name":"shaurya singhal"},{"age":20}]}):
    print(user)
    # return shaurya 



# $gt     >
# $lt     <
# $gte    >=
# $lte    <=
# $in     one of these values
# $or     either condition
# $and    both conditions





