import numpy as np
import pandas as pd
np.random.seed(101)
array = np.random.randint(10,50,(10,5))
df = pd.DataFrame(data=array,index ="A B C D E F g h i j".split(), columns="val1 val2 val3 val4 val5".split())
print(df)
print(f"\ndf.loc\n{df.loc["A":"D"]}")
print(f"\ndf.iloc\n{df.iloc[0:4]}")
print(f"\ndf.loc\n{df.loc["C","val4"]}")



