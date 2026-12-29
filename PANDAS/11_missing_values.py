import pandas as pd 
import numpy as np  #! so we can add missing values in the data

df = pd.read_csv(r"D:\DESKTOP\RANDOM ASS PROJECT\PANDAS\student.csv")

#* Create some missing values for practice
df.loc[2, "Marks"] = np.nan
df.loc[5, "Age"] = np.nan
df.loc[10, "Attendance"] = np.nan

print(df)
print()

# 1. find missing values
print(df.isna())   # this gives true or false 
print()
#?  OR WE CAN USE ISNULL()

# this will tell the number of missing values in each column
print(df.isna().sum())
print()

# 2. finding rows containg missing values
print(df[df["Marks"].isna()])
print()


# 3. show rows that dont have missing values 
print(df[df["Marks"].notna()])
print()


# 4. remove the mssing value rows
print(df.dropna())  #! this will drop the rows with nan values
print()


# 5. fill missing values 
df["Marks"] = df["Marks"].fillna(0)

print(df)
print()


# 6. fill the missing value with average
df["Attendance"] = df["Attendance"].fillna(df["Attendance"].mean())
print(df)