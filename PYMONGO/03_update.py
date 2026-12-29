from db import users

users.update_one( 
    {"name":"shaurya singhal"}, 
    {"$set":{"age":20}} 
) 

# {"name":"shaurya singhal"} --> Find a document where the name is Shaurya. 
# {"$set":{"age":20}} -->  Change this field to this value. 
 
 
user = users.find_one({"name":"shaurya singhal"}) 
print(user) 
 
result = users.update_one( 
    {"name": "Shaurya"}, 
    {"$set": {"age": 21}} 
) 
 
print(result.modified_count) 
# OUTPUT 1