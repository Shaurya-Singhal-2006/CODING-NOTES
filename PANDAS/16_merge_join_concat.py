import pandas as pd

# These are used when you have multiple DataFrames and need to combine them.

df1 = pd.DataFrame({
    "name":["arnav","priya","rohan"],
    "marks":[85,79,90]
})

df2 = pd.DataFrame({
    "name":["shaurya","isha","saranshi"],
    "marks":[90,95,93]
})


# 1. CONCAT
print(pd.concat([df1,df2] , ignore_index=True))
#! ignore_index=True --> resets the indexing 
print()



# 2. MERGE

stu = pd.DataFrame({
    "Student_ID": [1, 2, 3],
    "Name": ["Aarav", "Priya", "Rohan"]
})

res = pd.DataFrame({
    "Student_ID": [1, 2, 3],
    "Marks": [85, 92, 76]
})

combine = pd.merge(stu,res,on="Student_ID")
#! Think of Student_ID as the connection.
print(combine)
print()

# 2.1 HOW = INNER
#? Only IDs that exist in both DataFrames are included.
print(pd.merge(stu,res,on="Student_ID",how="inner"))
print()


# 2.2 HOW = "LEFT"
#? Keeps every row from students.
#? If a student doesn't have a result, their marks will be NaN.
print(pd.merge(stu,res,on="Student_ID",how="left"))
print()


# 2.3 HOW = RIGHT
#? Keeps every row from results.
print(pd.merge(stu,res,on="Student_ID",how="right"))
print()


# 2.4 HOW = OUTER
#? Keeps everything from both DataFrames.
print(pd.merge(stu,res,on="Student_ID",how="outer"))
print()


#! inner → matching rows only
#! left  → everything from left
#! right → everything from right
#! outer → everything



# 3. JOIN
#* join() is another way to combine DataFrames, usually based on their index.

df3 = pd.DataFrame({
    "Name": ["Aarav", "Priya", "Rohan"]
}, index=[1, 2, 3])

df4 = pd.DataFrame({
    "Marks": [85, 92, 76]
}, index=[1, 2, 3])

print(df3.join(df4))