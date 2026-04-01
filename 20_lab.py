import numpy as np
import pandas as pd

df = pd.DataFrame({'val1':[2, 4, np.nan, 6, np.nan, 8, 10],
                    'val2':[123, np.nan, 456, np.nan, 789, 246, 357],
                    'val3':['France','Greece', 'USA', 'Japan','Sweden', 'Norway', 'Turkey']})
print(df)
print("\ncheck for nan\n")

print(df.isnull())
print("\nsum of nan\n")

print(df.isnull().sum())

print(len(df))
print("\n\n")
print("\npercentage of null\n")

print(df.isnull().sum()/len(df)*100)

print("\nnotnull\n")
df.notnull()

print(df)
print("\nsum of notnull\n")

print(df.notnull().sum())


print("\nsum of total no. of notnull\n")
print(df.notnull().sum().sum())


print("\nnotnull  in first col\n")
print(df["val1"].notnull())

print("\n datfram with values at notnull \n")
print(df[df["val1"].notnull()])

print("\nif any value is null in whole column\n")


print(df.isnull().any())

print("\nif any value is null rowwise in the whole row\n")
print(df.isnull().any(axis=1))


print("\nif any value is null in whole row with actuall value\n")

condition = df.isnull().any(axis=1)
print(df[condition])

print("\ncompliment of above condition\n")

print(df[~condition])

print("\ncheck if every element is satisfying the condition\n")

print(df.notnull().all())

print("\nif all value is not null in whole row \n")

print(df.notnull().all(axis = 1))






