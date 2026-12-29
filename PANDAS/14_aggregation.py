import pandas as pd

df = pd.read_csv(r"D:\DESKTOP\RANDOM ASS PROJECT\PANDAS\student.csv")


# 1. SUM  (Adds all values together.)
print(df["Marks"].sum())
print()

#! OR

print(df.groupby("Course")["Marks"].sum())
print()



# 2. MEAN  (Calculates the average.)
print(df["Marks"].mean())
print()


# 3. MEDIAN  (The middle value after sorting.)
print(df["Marks"].median())
print()


# 4. MIN (Smallest value)
print(df["Marks"].min())
print()


# 5. MAX (largest value)
print(df["Marks"].max())
print()


# 6. COUNT (Counts the number of non-empty values.)
print(df.groupby("Course")["Marks"].count())
print()


# 7. STD (This calculates standard deviation.)
print(df["Marks"].std())

#? The values are close together → low standard deviation.
#? The values are spread out → higher standard deviation.


# 8. AGG (calculate several statistics at once)
print(df["Marks"].agg(["count","max","min","std","sum","mean","median"]))
print()


# 9. different aggregation for different columns
print(df.groupby("Course").agg({"Marks":["mean","max","min"],"Attendance":["mean","max","min"]}))
print()

#! OR

print(df.groupby("Course")[["Marks","Attendance"]].agg(["mean","min","max"]))
#? we used [[]] in this because --> With modern Pandas, selecting multiple columns after groupby() should use double brackets.