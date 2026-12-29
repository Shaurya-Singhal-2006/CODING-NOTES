import pandas as pd

df = pd.read_csv(r"D:\DESKTOP\RANDOM ASS PROJECT\PANDAS\student.csv")


# 1. HEAD   
print(df.head())
#? first 5 rows 

print()


# 2. TAIL
print(df.tail())
#? last 5 rows


print()


# 3. SHAPE
print(df.shape)
#? number of rows and column


print()


# 4. COLUMNS
print(df.columns)
#? column name

print()


# 5. INFO
print(df.info())
#? data type and missing values

print()


# 6. DESCRIBE
print(df.describe())
#? Statistical summary