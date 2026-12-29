import pandas as pd

file_path = r"D:\DESKTOP\RANDOM ASS PROJECT\PANDAS\student_analysis.xlsx"


# 1. aee all the sheets in the excel file 
excel_file = pd.ExcelFile(file_path)
print(excel_file.sheet_names)
print()


# 2. reading a speciic sheet 
df= pd.read_excel(file_path,sheet_name="hight score")
print(df)
print()


#! creating multiple sheets
file_path = r"D:\DESKTOP\RANDOM ASS PROJECT\PANDAS\student.xlsx"

df = pd.read_excel(file_path,sheet_name="Sheet1")

high_score = df[df["Marks"] >= 85]
low_attwndance = df[df["Attendance"] < 75]

with pd.ExcelWriter(file_path,mode="a",engine="openpyxl",if_sheet_exists="replace") as writer:

    high_score.to_excel(writer,sheet_name="high score",index=False)

    low_attwndance.to_excel(writer,sheet_name="low attendance",index=False)




#! creatinga completely new workbook
file_path = file_path = r"D:\DESKTOP\RANDOM ASS PROJECT\PANDAS\student_report.xlsx"

with pd.ExcelWriter(file_path,engine="openpyxl") as writer:

    high_score.to_excel(writer,sheet_name="high score",index=False)
    
    low_attwndance.to_excel(writer,sheet_name="low attendance",index=False)



#! rading multiple sheet at once
all_sheet = pd.read_excel(file_path,sheet_name=None)
#? Give me all the sheets (sheet_name = None)

#* {
#*     "High Scorers": DataFrame,
#*     "Low Attendance": DataFrame
#* }

print(all_sheet["high score"])
print()
print(all_sheet["low attendance"])
print()
print(all_sheet.keys())  # give the sheet names