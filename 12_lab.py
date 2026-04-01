import numpy as np
import pandas as pd

np.random.seed(101)
df = pd.DataFrame(data= np.random.randn(6,5),index= "A B C D E F".split(), columns=["val1 val2 val3 val4 val5".split()])
print(df)

print(f"\n{df.values}")
print(f"\n{type(df.values)}")

print(f"\ndf.val1\n{df.val1}")
print(f"\ndatatype of df.val1\n{type(df.val1)}")

print(f"\ncolmn1 \n{df["val1"]}")
print(f"\ndatatype \n{type(df["val1"])}")

print(f"\n[].values \n{df["val1"].values}")
print(f"\ndatatype [].values \n{type(df["val1"].values)}")

print(f"\ncolmn1 in array form \n{df[["val1"]]}")
print(f"\ncolmn1 in array form \n{type(df[["val1"]])}")

print(df[["val1"]]["B":"D"])
print(type(df[["val1"]]["B":"D"]))
print(df[["val1"]][1:4])
print(type(df[["val1"]][1:4]))