import pandas as pd 

# 1. A Series = one-dimensional data.
marks = pd.Series([85,82,92,80,96])

print(marks)
print()

# 2. custom indexing for the marks data
marks1 = pd.Series([90,95,93], index=["shaurya","isha","saranshi"])

print(marks1)
