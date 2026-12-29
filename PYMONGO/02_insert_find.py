from db import users

# user info 
user = { 
    "name":"shaurya singhal", 
    "age": 19, 
    "course": "B.Tech CSE" 
} 
 
# inserting the data in the dataset 
result = users.insert_one(user)  
 
# prints the id of the object inserted  
print(result.inserted_id)    
 
 
# return the first document find in the dataet 
user = users.find_one() 
 
# to find a specific data from the dataset 
user = users.find_one({"name":"shaurya singhal"}) 
print(user) 

 
# to get all the document from the dataset 
# find crates a curson which contains many documents so we can loop through it  
for user in users.find(): 
    print(user)