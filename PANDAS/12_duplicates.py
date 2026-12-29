import pandas as pd

df = pd.read_csv(r"D:\DESKTOP\RANDOM ASS PROJECT\PANDAS\student.csv")


# 1. checking the deplicates
print(df.duplicated())
print()


# 2. counting duplicates
print(df.duplicated().sum())
print()


# 3. displaying duplicated rows
print(df[df.duplicated()])
print()


# 4. remove duplicated rows
#! df = df.drop_duplicates()


# 5. duplicates based on specific column
print(df.duplicated("Name"))
print()


# 6. keep the last occurance
#! df = df.drop_duplicates("Name",keep="last")