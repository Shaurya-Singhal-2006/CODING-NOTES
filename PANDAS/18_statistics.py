import pandas as pd

df = pd.read_csv(r"D:\DESKTOP\RANDOM ASS PROJECT\PANDAS\student.csv")

#* 1. MEAN (average)
print(df["Marks"].mean())
print()


#* 2. MEDIAN (the middle value)
print(df["Marks"].median())
print()


#* 3. MODE (the most frequently occuring value)
print(df["Course"].mode())
print()

#* 4. VARIANCE (measures how spread the data is)
print(df["Marks"].var())
print()

#? Low variance
#? → values are close together
#? High variance
#? → values are spread out


#* 5. STANDARD DEVIATION (Standard deviation is essentially the square root of variance.)
print(df["Marks"].std())
print()


#* 6. RANGE 
print(df["Marks"].max() - df["Marks"].min())
print()
# Pandas doesn't have a direct range() statistic, but we can calculate it


#* 7. PERCENTILE

#? 1. 25th percentile
print(df["Marks"].quantile(0.25))
print()

#? 2. 50th percentile
print(df["Marks"].quantile(0.50))
print()

#? 3. 75th percentile
print(df["Marks"].quantile(0.75))
print()

#? MULTIPLE PERCENTILE
print(df["Marks"].quantile([0.25,0.50,0.75]))
print()


#* 8. CORRELATION

#todo  [ Correlation tells us how strongly two numerical variables are related. ]
#! Does attendance have a relationship with marks?

print(df["Marks"].corr(df["Attendance"]))
print()

#? +1 → Strong positive relationship
#?  0 → No linear relationship
#? -1 → Strong negative relationship


#* 9. CORRATION MATRIX 
print(df[["Age","Marks","Attendance"]].corr())
print()


#* 10. DESCRIBE
print(df.describe())

#? count
#? mean
#? std
#? min
#? 25%
#? 50%
#? 75%
#? max
