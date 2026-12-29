from db import email



# 1. LIMIT --> Give me at most documents.
for em in email.find().limit(5):
    print(em)

print()

# 2. SKIP --> tells MongoDB how many documents to skip.

for em in email.find().skip(5).limit(3):
    print(em)



# page = 3
# limit = 10

# skip = (page - 1) × limit

# we can control how much to show on each page on the website