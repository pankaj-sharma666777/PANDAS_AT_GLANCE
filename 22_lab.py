import numpy as np
import pandas as pd

df = pd.DataFrame({'val1':[2, 4, np.nan, 6, np.nan, 8, 10],
                    'val2':[123, np.nan, 456, np.nan, 789, 246, 357],
                    'val3':['France','Greece', 'USA', 'Japan','Sweden', 'Norway', 'Turkey']})
print(df)

print("\nfill null with 100000\n")

print(df.fillna(100000))

print("\nonly colmn 1\n")

print(df["val1"].fillna(100000))


print("\noriginal is...\n")


print(df)

print("\n mean \n")

# print(df.mean())
# print(df.fillna(df.mean()))

print("\n100000,200000\n")
print(df.fillna({"val1":100000,"val2":200000}))
print(df)
print("\nfill nan of col1 with mean of col2\n")


print(df["val1"].fillna(df["val2"].mean()))

print("\n\n")


print(df["val3"][0::2])

df["val3"].fillna("Turkey")
print(df["val3"].fillna("Turkey"))

print("\nffill\n")

# print(df.fillna(method ="ffill"))
# print(df.fillna(method ="pad"))
# print(df.fillna(method ="bfill"))
# print(df.fillna(method ="backfill"))









