import numpy as np 
import pandas as pd

x= np.arange(0,28).reshape(7,4)
print(x)
df = pd.DataFrame(data=x,columns=["val1","val2","val3","val4"])
print("\noriginal\n")
print(df)

print("\ndrop val3,val4\n")

print(df.drop(["val3","val4"], axis = 1))
print("\nno change in original\n")


print(df)

print(df.drop(["val3","val4"], axis = 1,inplace=True))
print("\nthere is also change in original\n")

print(df)

print(df.drop([2,5], axis = 0,inplace=True))
print(df)