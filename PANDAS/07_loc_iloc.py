import pandas as pd 

df = pd.read_csv(r"D:\DESKTOP\RANDOM ASS PROJECT\PANDAS\student.csv")


#todo { iloc }
# 1. iloc → position (row)
print(df.iloc[2])

# we can also specify column 
print(df.iloc[2,4])


#! data structure

#? 0 = Student_ID
#? 1 = Name
#? 2 = Age
#? 3 = Gender
#? 4 = Course
#? 5 = Marks
#? 6 = Attendance

print()

# 2. loc works using labels.
print(df.loc[2,"Name"])
print()


# ILOC
print(df.iloc[0:5]) 
#? 5-1 ---> 4 till 4 it is visible 

print()


#todo [ LOC ]
print(df.loc[0:5])
#? this includes the 5 

print()

# SELECTING SPECIFIC COLUMNS
print(df.loc[:,"Name"])
#? : --> means all rows

print()

# to select multiple column
print(df.loc[:,["Name","Age"]])



#! LOC IS VERY USEFULL FOR FILTERING 
print(df.loc[df["Marks"] > 80])

print()

print(df.loc[df["Marks"] > 80,["Name","Age"]])