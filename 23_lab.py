import numpy as np
import pandas as pd
np.random.seed(101)
df = pd.DataFrame(data = np.random.randn(6,5),index = "A B C D E F".split(),columns = "val1 val2 val3 val4 val5".split())

print(df)

print("\n\n")

print(df.reset_index())
df.reset_index(drop=True, inplace=True)

print("\n\n")

print(df)


example = ['TR','F','NL','RUS','AUS','AZ']

df["new_index"] = example
print(f"\nsetting{example} as new_index\n")

print(df.set_index("new_index"))

print("\nnow original is\n")

print(df)

print("\nnow there is change in original\n")
df.set_index("new_index",inplace=True)

print(df)







