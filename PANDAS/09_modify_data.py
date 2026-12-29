import pandas as pd

df = pd.read_csv(r"D:\DESKTOP\RANDOM ASS PROJECT\PANDAS\student.csv")


# 1. creates a new column 
df["Passes"] = df["Marks"] >= 50

print(df)
print()


# 2. creating a calculated column 
df["Bonus_marks"] = df["Marks"] + 5
#? this will add 5 to all the existing marks 

print(df)
print()


# 3. creating percentage column
df["percentage"] = (df["Marks"] / 100)*100

print(df)
print()


# 4. modifying an existing column
#! df["Marks"] = df["Marks"] + 2
#? this will modify the marks


# 5. removing a column
df = df.drop("Bonus_marks",axis=1)

#? axis=0 → rows
#? axis=1 → columns

print(df)
print()


#* IF WE WANT TO REMOVE MULTIPLE COLUMN 
#! df = df.drop(["Bonus_marks","percentage"],axis=1)