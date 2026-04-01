import numpy as np
import pandas as pd

df = pd.DataFrame({'val1':[2, 4, np.nan, 6, np.nan, 8, 10],
                    'val2':[123, np.nan, 456, np.nan, 789, 246, 357],
                    'val3':['France','Greece', 'USA', 'Japan','Sweden', 'Norway', 'Turkey']})
print(df)

print("\ndelete null\n")

print(df.dropna())


print("\ncolumnwise\n")
print(df.dropna(axis=1))

df["val4"] = np.nan
print("\n4th colmn is nan\n")

print(df)
print("\n\n")

print(df.dropna(how="all"))

print("\nno change in the above untill axis parameter is given\n")
print("\nbut if axis = 1\n")

print(df.dropna(how="all",axis=1))


print("\nno change in original\n")
print(df)

print("\nif inplace= true then\n")

df.dropna(how="all",axis= 1, inplace= True)

print(df)


