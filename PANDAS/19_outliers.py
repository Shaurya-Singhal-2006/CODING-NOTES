import pandas as pd

df = pd.read_csv(r"D:\DESKTOP\RANDOM ASS PROJECT\PANDAS\student.csv")

# An outlier is a value that is unusually far away from most of the other values.

#!  OUTLIER CAN AFFECT CALCULATIONS:

#? Mean
#? Standard deviation
#? Correlation
#? Machine learning models


# 1. IQR method

#* INTERQUARTILE RANGE
#? IQR = Q3 - Q1

Q1 = df["Marks"].quantile(0.25)
Q3 = df["Marks"].quantile(0.75)

IQR = Q3 - Q1
print(IQR)

#* Q1
#*  ↓
#* 25% of data

#* Q3
#*  ↓
#* 75% of data
#* IQR = Q3 - Q1

#! calculate the boundaries

lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR
print("lower bound",lower_bound)
print("upper bound",upper_bound)

# todo [Anything outside these boundaries is considered an outlier by this rule.]


# finding the outliers
print(df[(df["Marks"] < lower_bound) | (df["Marks"] > upper_bound)])
print()


# finding non outlier 
print(df[(df["Marks"] >= lower_bound) & df["Marks"] <= upper_bound])
print()


# removing the outlier 
df = df[(df["Marks"] >= lower_bound) & df["Marks"] <= upper_bound]




# todo [ applying this to multiple column ]

numerical_col = ["Age","Attendance","Marks"]

for column in numerical_col:

    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    outlier = df[(df[column] < lower_bound) | (df[column] > upper_bound)]

    print("column --> ",column)
    print("number of outlier -->",len(outlier))
    print(outlier)