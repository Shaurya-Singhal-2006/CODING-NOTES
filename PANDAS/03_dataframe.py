import pandas as pd

# custom data 
data = {
    "Name": ["Rahul", "Priya", "Aman", "Neha", "Karan"],
    "Age": [20, 21, 19, 22, 20],
    "Marks": [85, 92, 76, 35, 68]
}

#! data to dataframe
df = pd.DataFrame(data)


# 1. Tells the number of rows and column in the dataframe
print(df.shape) 
#? (5, 3) --> 5 rows and 3 column 


# 2. Tells the column name
print(df.columns)
#? Index(['Name', 'Age', 'Marks'], dtype='str')


# 3. Tells the data type in the each column
print(df.dtypes)
#? Name       str
#? Age      int64
#? Marks    int64