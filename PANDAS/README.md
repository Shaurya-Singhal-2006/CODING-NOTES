# 🐼 pandas

[← Coding Notes](../README.md)

<img align="right" width="176" src="../.github/readme/pandas.gif" alt="">

These 24 lessons use student records to explore a common question. How do marks and attendance vary by course? Follow the data from a CSV through selection, cleaning and grouping to an Excel report.

[Student CSV](student.csv) · [Student workbook](student.xlsx) · [Course averages](course_average.xlsx)

<br clear="right">

## 💻 Working with the files

Install the Python packages used by the examples with `python -m pip install pandas numpy openpyxl`. Run the snippet below from the `PANDAS` directory so that Python can find `student.csv`.

Several lesson scripts contain absolute Windows paths. Point those paths at your local copies before running them. Lessons 20–24 can overwrite workbooks, so keep the supplied files as originals and experiment on copies.

## 📖 Lesson guide

| Topic | What to look for | Open the lessons |
| --- | --- | --- |
| Data structures | A Series holds one labeled sequence. A DataFrame lines up multiple columns on a shared index. | [01 Introduction](01_pandas_intro.py) · [02 Series](02_series.py) · [03 DataFrames](03_dataframe.py) |
| Import and inspect | Check column names, row counts and types before calculating a summary. | [04 Read a CSV](04_reading_data.py) · [05 Inspect the data](05_inspecting_data.py) |
| Select rows and columns | Use `loc` for labels and `iloc` for positions. Combine conditions to select a subset of students. | [06 Select columns](06_selecting_data.py) · [07 loc and iloc](07_loc_iloc.py) · [08 Filter rows](08_filtering_data.py) |
| Prepare data | Update values, sort records and see how missing or repeated rows change a calculation. | [09 Modify](09_modify_data.py) · [10 Sort](10_sorting_data.py) · [11 Missing values](11_missing_values.py) · [12 Duplicates](12_duplicates.py) |
| Summarize | Group rows by a category and compute one or more measures for each group. | [13 Group by course](13_groupby.py) · [14 Aggregate](14_aggregation.py) · [15 Apply functions](15_apply_functions.py) |
| Combine and analyze | Match records across tables, work with dates and identify unusual values. | [16 Merge, join and concatenate](16_merge_join_concat.py) · [17 Dates](17_datetime.py) · [18 Statistics](18_statistics.py) · [19 Outliers](19_outliers.py) |
| Excel files | Read a sheet, export a filtered table and update an existing workbook. | [20 Read](20_reading_excel.py) · [21 Write](21_writing_excel.py) · [22 Add rows](22_adding_rows_excel.py) · [23 Update](23_updating_excel.py) · [24 Multiple sheets](24_multiple_excel_sheets.py) |

## 📊 Which course has the highest average mark?

The supplied CSV has **31 rows and 7 columns**. In [lesson 13](13_groupby.py), `groupby("Course")` puts students from the same course together. Selecting `Marks` before calling `mean()` gives one average per course.

```python
import pandas as pd

df = pd.read_csv("student.csv")
averages = df.groupby("Course")["Marks"].mean()
print(averages.round(2))
```

| Course | Average marks |
| --- | ---: |
| BBA | 79.71 |
| BCA | 80.88 |
| BSc | 78.00 |
| BTech | 82.33 |

**BTech** has the highest average in this file. Change `"Marks"` to `"Attendance"` to compare attendance across the same four groups.

## 📁 Workbook guide

- [Student output](students_output.xlsx) contains the exported records in a sheet named `Student`.
- [High scores](high_scores.xlsx) and [Course averages](course_average.xlsx) hold individual reports.
- [Student analysis](student_analysis.xlsx) collects three sheets. The high-score tab is spelled `hight score` in this file, which matters when passing `sheet_name`.
- [Student report](student_report.xlsx) uses `high score` and `low attendance`. Check `pd.ExcelFile("student_report.xlsx").sheet_names` before selecting a sheet.

For the SQL equivalent of grouping rows, see [GROUP BY and HAVING](../MY%20SQL/14_group_by_and_having.sql).
