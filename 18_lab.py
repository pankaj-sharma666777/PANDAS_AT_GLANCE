import numpy as np 
import pandas as pd

x= np.arange(0,28).reshape(7,4)
print(x)
df = pd.DataFrame(data=x,columns=["val1","val2","val3","val4"])
print("\noriginal\n")
print(df)

print("\nadding val1,val2\n")

print(df["val1"] + df["val2"])
print("\nadding new col val5\n")


df["val5"] = df["val1"] + df["val2"]

print(df)
print("\nadding new col val6 as sum of col3 ,col4\n")


df["val6"] = df["val3"] + df["val4"]

print(df)

np.arange(28,35)
df["val7"] = np.arange(28,35)
print("\nadding new col val7\n")


print(df)

print("\nadding new col val8\n")

df["val8"] = [35,36,37,38,39,40,41]
print(df)

