import pandas as pd 

df = pd.read_excel(r"D:\DESKTOP\RANDOM ASS PROJECT\PANDAS\student.xlsx")



# 1. Change the sheet name 
df.to_excel(r"D:\DESKTOP\RANDOM ASS PROJECT\PANDAS\students_output.xlsx",sheet_name="Student",index=False)



# 2. write flter data
high_scores = df[df["Marks"]> 80]
high_scores.to_excel(r"D:\DESKTOP\RANDOM ASS PROJECT\PANDAS\high_scores.xlsx",index=False)



# 3. write analysis reult to excel
course_average = df.groupby("Course")["Marks"].mean()
course_average.to_excel(r"D:\DESKTOP\RANDOM ASS PROJECT\PANDAS\course_average.xlsx")



#! writing multiply dataframe to one excel file

#? Students
#? High Scorers
#? Course Analysis

with pd.ExcelWriter(r"D:\DESKTOP\RANDOM ASS PROJECT\PANDAS\student_analysis.xlsx") as writer:

    df.to_excel(writer,sheet_name="student",index=False)

    high_scores.to_excel(writer,sheet_name="hight score",index=False)

    course_average.to_excel(writer,sheet_name="average")

# todo [IMPORTANT]