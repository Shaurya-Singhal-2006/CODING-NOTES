import pandas as pd 

df = pd.read_excel(r"D:\DESKTOP\RANDOM ASS PROJECT\PANDAS\student.xlsx")

#? Student_ID = 32
#? Name = "Raj"
#? Age = 20
#? Gender = "Male"
#? Course = "BCA"
#? Marks = 82
#? Attendance = 88


# 1. adding a row using LOC
df.loc[len(df)] = [32,"Raj",20,"Male","BCA",82,88]
#todo (Put the new row at the next available index)

print(df.tail())


# saving the new row to excel file
df.to_excel(r"D:\DESKTOP\RANDOM ASS PROJECT\PANDAS\student.xlsx",index=False)


# adding a row using a dictonary
new_student = {
    "Student_ID": 32,
    "Name": "Raj",
    "Age": 20,
    "Gender": "Male",
    "Course": "BCA",
    "Marks": 82,
    "Attendance": 88
}

new_row = pd.DataFrame([new_student])

df = pd.concat([df,new_row],ignore_index=True)
print(df.tail())


#! list → order matters 📌
#! dictionary → keys matter 🔑