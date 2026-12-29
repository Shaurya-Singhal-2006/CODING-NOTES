import pandas as pd 

df = pd.read_csv(r"D:\DESKTOP\RANDOM ASS PROJECT\PANDAS\student.csv")

# 1. to print a single column
print(df["Name"])


print()


# 2. to print multiple column
print(df[["Name","Age"]])