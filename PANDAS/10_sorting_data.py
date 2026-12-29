import pandas as pd

df = pd.read_csv(r"D:\DESKTOP\RANDOM ASS PROJECT\PANDAS\student.csv")


# 1. Highest marks first 
print(df.sort_values("Marks",ascending=False))
#? high -> low
print()



# 2. Sort by multiple columns
print(df.sort_values(["Marks","Attendance"],ascending=[True,True]))
print()


# 3. Sorting and keeping only certain column
print(df.loc[:,["Marks","Name","Attendance"]].sort_values("Marks",ascending=False))
print()


#* IF WE WANT TO SAVE THE SORTING IN DATA FRAME THEN 
#! df = df.sort_values("Marks")