from db import email

# MongoDB needs an efficient way to find that email.
# An index helps MongoDB find data much faster.

# emails = [
#     {
#         "name": "Shaurya",
#         "email": "shaurya@example.com"
#     },
#     {
#         "name": "Rahul",
#         "email": "rahul@example.com"
#     },
#     {
#         "name": "Aman",
#         "email": "aman@example.com"
#     },
#     {
#         "name": "Priya",
#         "email": "priya@example.com"
#     },
#     {
#         "name": "Ananya",
#         "email": "ananya@example.com"
#     },
#     {
#         "name": "Karan",
#         "email": "karan@example.com"
#     },
#     {
#         "name": "Riya",
#         "email": "riya@example.com"
#     },
#     {
#         "name": "Arjun",
#         "email": "arjun@example.com"
#     },
#     {
#         "name": "Neha",
#         "email": "neha@example.com"
#     },
#     {
#         "name": "Vivek",
#         "email": "vivek@example.com"
#     }
# ]

# email.insert_many(emails)



# 1. CREATE AN INDEX

# email.create_index("email")
# Search faster

# Remove the normal index
# email.drop_index("email_1")

# Create a unique index
email.create_index("email", unique=True)
# Search faster and don't allow duplicate values.


# See indexes
for index in email.list_indexes():
    print(index)



#    DUPLICATE KEY ERROR

from pymongo.errors import DuplicateKeyError

try:
    email.insert_one({"name":"Test" , "email":"shaurya@example.com"})
    print("added successfully")
    
except DuplicateKeyError:
    print("email alread exist")