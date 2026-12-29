from db import users

# delete any data 
users.delete_one({"age":19}) 
 

result = users.delete_one({"name": "Shaurya"}) 
print(result.deleted_count) 
# GIVES THE NO. DELETE DOCUMENT