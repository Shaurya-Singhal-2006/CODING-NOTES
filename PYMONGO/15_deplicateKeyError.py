from db import email

email.create_index("email", unique=True)
# to create a uniqu index


#    DUPLICATE KEY ERROR

from pymongo.errors import DuplicateKeyError

try:
    email.insert_one({"name":"Test" , "email":"shaurya@example.com"})
    print("added successfully")
    
except DuplicateKeyError:
    print("email alread exist")



username = input("enter the name :")
email_in = input("enter the email :")

try:
    email.insert_one({"name":username, "email":email_in})
    print("added !!")
except:
    print("already exist email")