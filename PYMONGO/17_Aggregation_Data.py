from db import students

# data = [
#     {"name": "Aarav", "age": 19, "stream": "CSE"},
#     {"name": "Vivaan", "age": 20, "stream": "CSE"},
#     {"name": "Aditya", "age": 21, "stream": "ECE"},
#     {"name": "Arjun", "age": 19, "stream": "IT"},
#     {"name": "Kabir", "age": 22, "stream": "ME"},
#     {"name": "Vihaan", "age": 20, "stream": "CSE"},
#     {"name": "Reyansh", "age": 21, "stream": "IT"},
#     {"name": "Aryan", "age": 19, "stream": "ECE"},
#     {"name": "Krishna", "age": 22, "stream": "CSE"},
#     {"name": "Ishaan", "age": 20, "stream": "CE"},
#     {"name": "Rohan", "age": 21, "stream": "ME"},
#     {"name": "Ansh", "age": 19, "stream": "IT"},
#     {"name": "Dhruv", "age": 22, "stream": "ECE"},
#     {"name": "Advait", "age": 20, "stream": "CSE"},
#     {"name": "Yuvan", "age": 21, "stream": "CE"},
#     {"name": "Ayaan", "age": 19, "stream": "IT"},
#     {"name": "Dev", "age": 22, "stream": "CSE"},
#     {"name": "Rudra", "age": 20, "stream": "ECE"},
#     {"name": "Atharv", "age": 21, "stream": "ME"},
#     {"name": "Kian", "age": 19, "stream": "CE"}
# ]
# students.insert_many(data)

# 1. $group --> Group documents together

result = students.aggregate([{"$group":{"_id":"$stream","count":{"$sum":1}}}])
# when we using aggricate we need to use [] brackets 
# group student accordint to there stream 
# count how many students are there in that group 

for stu in result:
    print(stu)


print()
# 2. MATCH --> filter before grouping

# How many students aged 20 or older are in each stream?
result = students.aggregate([{"$match":{"age":{"$gte":20}}},{"$group":{"_id":"$stream","count":{"$sum":1}}}])

for stu in result:
    print(stu)

print()

# 3. AVG --> calculate average
# average age of the whole dataset 
result = students.aggregate([{"$group":{"_id":None,"average_age":{"$avg":"$age"}}}])

for res in result:
    print(res)

print()
# average age in every group
result = students.aggregate([{"$group":{"_id":"$stream","age":{"$avg":"$age"}}}])

for res in result:
    print(res)


print()
# 4. MIN and MAX --> we can find the min and max value 
result = students.aggregate([{"$group":{"_id":"$stream","youngest":{"$min":"$age"},"oldest":{"$max":"$age"}}}])

for res in result:
    print(res)