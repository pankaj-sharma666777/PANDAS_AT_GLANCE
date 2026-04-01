import numpy as np
import pandas as pd

x = np.random.randint(10,50,size=6)
y = np.random.randint(10,50,size=6)
z = np.random.randint(10,50,size=6)
t = np.random.randint(10,50,size=6)

dict_example = {"val1":x,"val2":y,"val3":z,"val4":t}

df = pd.DataFrame(dict_example)

print(df)
print(df.head)
print(f"\nhead\n{df.head()}")
print(f"\ntail\n{df.tail()}")
print(f"\nhead(3)\n{df.head(3)}")
print(f"\ntail(3)\n{df.tail(3)}")
print(f"\ncolumns\n{df.columns}")
print("\n\n")
print([i for i in df.columns])

df.columns = ["new1","new2","new3","new4"]

print(f"\ncolumns changed\n{df}")

print(f"\nvalues\n{df.values}")
print(f"\ndatatype of df.values\n{type(df.values)}")
print(f"\ndatatype of df\n{type(df)}")
print(f"\nvalues\n{df.shape}")
print(f"\nvalues\n{df.ndim}")
print(f"\nvalues\n{df.size}")

