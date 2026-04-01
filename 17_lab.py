import numpy as np
import pandas as pd
np.random.seed(101)
array = np.random.randint(10,50,(10,5))
df = pd.DataFrame(data=array,index ="A B C D E F g h i j".split(), columns="val1 val2 val3 val4 val5".split())
print(df>20)
print(f"\n\n\n{df[df>20]}")
print(f"\n\n{df["val1"]<20}")
# print(f"\n\n{df[df["val1"]]<20}")
print(f"\n\n{df[df["val1"]<20]}")
print(f"\n\n{df[df["val1"]<20]["val2"]}")
print(f"\n\n{df[df["val1"]<20][["val2"]]}")
print(f"\n\n{df[df["val1"]<20][["val2","val5"]]}")
print("\nusing and\n")
print(df[(df["val1"]>20) & (df["val4"]<18)])
print("\nusing or\n")

print(df[(df<35) | (df["val5"]>20)])

print("\nusing loc\n")
print(df.loc[df.val2 > 25, ["val2","val3","val5"]])
