import pandas as pd

df = pd.read_csv(r"D:\DESKTOP\RANDOM ASS PROJECT\PANDAS\student.csv")


# 1. creating a excel file 
df.to_excel( r"D:\DESKTOP\RANDOM ASS PROJECT\PANDAS\student.xlsx",index=False)
#? Without index=False, that index gets written into Excel as an extra column.

# 2. reading the excel file
df_excel = pd.read_excel(r"D:\DESKTOP\RANDOM ASS PROJECT\PANDAS\student.xlsx")
print(df_excel)
print()


#* 3. read a specific sheet
df = pd.read_excel(r"D:\DESKTOP\RANDOM ASS PROJECT\PANDAS\student.xlsx",sheet_name="Sheet1")


#* 4. see all sheet names
excel_file = pd.ExcelFile(r"D:\DESKTOP\RANDOM ASS PROJECT\PANDAS\student.xlsx")
print(excel_file.sheet_names)
print()


#* 5. read multiple sheets
df = pd.read_excel(r"D:\DESKTOP\RANDOM ASS PROJECT\PANDAS\student.xlsx",sheet_name=None)
print(df)