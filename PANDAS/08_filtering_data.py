import pandas as pd 

df = pd.read_csv(r"D:\DESKTOP\RANDOM ASS PROJECT\PANDAS\student.csv")

print(df[df["Marks"] > 90])

# df["marks"] > 80 creates a table like

#? True
#? True
#? False
#? True
#? False
#? ...

#! Pandas then keeps only the rows where the result is True.

print()

# less then 
print(df[df["Marks"] < 70])

print()

# equal to
print(df[df["Course"] == "BCA"])

print()


#todo [ MULTIPLE CONDITION ]

# 1. AND 

print(df[(df["Course"] == "BTech") & (df["Marks"] > 80)])
print()

# 2. OR 

print(df[(df["Marks"] > 90) | (df["Attendance"] > 90)])
print()



# FILTERING + SELECTING COLUMN 

print(df.loc[df["Marks"] > 80,["Name","Age","Course"]])
print()



#  ISIN
print(df[(df["Course"] == "BTech") | (df["Course"] == "BCA")])
print()

#! rather than this we can use isin

print(df[df["Course"].isin(["BCA","BTech"])])