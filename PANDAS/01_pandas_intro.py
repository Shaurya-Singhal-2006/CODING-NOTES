import pandas as pd 
# importing pasdas lib as pd 

#? custom data set made 
data = {
    "name" : ["shaurya","isha","saranshi"],
    "age" : [19,20,21],
    "marks" : [80,95,90]
}

#! This converts our dictionary into a Pandas DataFrame.
df = pd.DataFrame(data)

# printing df
print(df)