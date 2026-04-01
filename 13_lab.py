import numpy as np
import pandas as pd
np.random.seed(101)
df = pd.DataFrame(data= np.random.randn(6,5),index ="A B C D E F".split(), columns="val1 val2 val3 val4 val5".split())
print(df)
print(df[["val2","val5"]])
print(f"\nnd and 5th column\n{df[["val2","val5"]]}")
variable = df[["val3","val4"]]
print(variable)
print(df["B":"D"])
print(df[1:4])
print(df["E":"E"])
print(df["E":"E"]["val2","val5"])
