import pandas as pd

df = pd.read_csv(
    r"D:\DESKTOP\RANDOM ASS PROJECT\PANDAS\student.csv"
)

df["Join_Date"] = [
    "2026-01-10",
    "2026-01-15",
    "2026-01-20",
    "2026-02-05",
    "2026-02-10",
    "2026-02-15",
    "2026-02-20",
    "2026-03-01",
    "2026-03-05",
    "2026-03-10",
    "2026-03-15",
    "2026-03-20",
    "2026-03-25",
    "2026-04-01",
    "2026-04-05",
    "2026-04-10",
    "2026-04-15",
    "2026-04-20",
    "2026-04-25",
    "2026-05-01",
    "2026-05-05",
    "2026-05-10",
    "2026-05-15",
    "2026-05-20",
    "2026-05-25",
    "2026-06-01",
    "2026-06-05",
    "2026-06-10",
    "2026-06-15",
    "2026-06-20",
    "2026-06-25"
]

# convert the column to datetime
df["Join_Date"] = pd.to_datetime(df["Join_Date"])
print(df)
print()

print(df.dtypes)
#? Join_Date     datetime64[us]


# get the year
df["Year"] = df["Join_Date"].dt.year
print(df.head())
print()


# get the month
df["Month"] = df["Join_Date"].dt.month
print(df.head())
print()


# get the date
df["Date"] = df["Join_Date"].dt.day
print(df.head())
print()


# get the day of the week
df["Day_name"] = df["Join_Date"].dt.day_name()
print(df.head())
print()


# filter using dates
print(df[df["Join_Date"] < "2026-02-15"])
print()
#! OR 

date = pd.to_datetime("2026-02-15")
#? print(df[df["Join_Date"] > date])


# sort by date
print(df.sort_values("Join_Date",ascending=False))
print()

# today date 
today_date = pd.Timestamp.today()
print(today_date)
print()

#! we can calculate the number of days since joining
df["Days_since_joining"] = (today_date - df["Join_Date"]).dt.days
print(df)



#! IMPORTANT

#? df["Date"].dt.year
#? df["Date"].dt.month
#? df["Date"].dt.day
#? df["Date"].dt.day_name()

#* Date column
#*      ↓
#*    .dt
#*      ↓
#* year / month / day / weekday

print(df.groupby(["Month","Gender"])["Student_ID"].count())