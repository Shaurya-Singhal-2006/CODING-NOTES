import pandas as pd

df = pd.read_csv(r"D:\DESKTOP\RANDOM ASS PROJECT\PANDAS\student.csv")

#* 1. groupby
group = df.groupby("Course")

# Group by Course → take Marks → calculate average.
print(df.groupby("Course")["Marks"].mean())
print()


# count student in each course
print(df.groupby("Course")["Student_ID"].count())
print()


# average attendence in each group
print(df.groupby("Course")["Attendance"].mean())
print()


#* 2. multiple calculations
# ! agg
print(df.groupby("Course")["Marks"].agg(["mean","max","min","count"]))
print()


#TODO    [ group by multiple column ]
print(df.groupby(["Course","Gender"])["Marks"].mean())

# ? BCA + Male
# ? BCA + Female
# ? BSc + Male
# ? BSc + Female
# ? ...


# basic pattern to remember
# ! df.groupby("COLUMN")["COLUMN_TO_ANALYZE"].FUNCTION()