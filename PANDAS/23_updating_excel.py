import pandas as pd

file_path = r"D:\DESKTOP\RANDOM ASS PROJECT\PANDAS\student.xlsx"

df = pd.read_excel(file_path, sheet_name="Sheet1")

# 1. updating one student marks 
#? df.loc[condition, column] = new_value
df.loc[df["Student_ID"] == 19, "Marks"] = 90
print(df[df["Student_ID"] == 19])
print()


# 2. updating multiple column
df.loc[df["Student_ID"] == 14,["Marks","Attendance"]] = [75,90]
print(df[df["Student_ID"] == 14])
print()


# 3. updating multiple rows using a condition
#? suppose we want to give +2 marks to every BCA student 
df.loc[df["Course"] == "BCA","Marks"] += 2
print(df[df["Course"] == "BCA"])



#* save the updated dataframe to excel
#! This replaces only the Sheet1 data while keeping your other sheets, such as High Scorers.
with pd.ExcelWriter(file_path,mode="a",engine="openpyxl",if_sheet_exists="replace") as writer:

    df.to_excel(writer,sheet_name="Sheet1",index=False)

#? mode = "a" -->                (append) "The Excel file already exists. Open it and let me add/modify sheets instead of creating a completely new file."
#? engine="openpyxl" -->         "Use the openpyxl library to communicate with the Excel .xlsx file."
#? if_sheet_exists="replace" --> Delete the existing Sheet1 and create a new Sheet1 containing my updated DataFrame.

#todo {meaning of the full function} --> "Open my existing Excel file, use openpyxl to work with it, and if the sheet I'm writing to already exists, replace that sheet."