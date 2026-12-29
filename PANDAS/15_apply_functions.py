import pandas as pd

df = pd.read_csv(r"D:\DESKTOP\RANDOM ASS PROJECT\PANDAS\student.csv")
#* apply() becomes useful when the built-in Pandas functions aren't enough and you want to apply your own logic to your data.


#* adding 5 marks to each student (function)

def add_5(marks):
    return marks + 5

df["new_marks"] = df["Marks"].apply(add_5)
print(df[["Name","Marks","new_marks"]])
print()



#?  lambda
#   df["new_marks"] = df["Marks"].apply(lambda x: x + 5)
#!  Take x and return x + 5. 


#* creating grade

def grading(marks):

    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 60:
        return "D"
    else:
        return "F"

df["Grades"] = df["Marks"].apply(grading)
print(df[["Name","Marks","Grades"]])
print()


#* multiply column

def check(row):
    if row["Marks"] >= 80 and row["Attendance"] >= 80:
        return "Good"
    else:
        return "Need Improvement"

df["Status"] = df.apply(check,axis=1)
#! Apply the function row by row. (axis=1)

print(df[["Name","Marks","Attendance","Status"]])
print()
#? axis=0 → column-wise
#? axis=1 → row-wise