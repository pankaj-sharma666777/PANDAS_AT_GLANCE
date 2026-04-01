import numpy as np
import pandas as pd

array_example =np.random.randint(0,50,(4,4))

print(array_example)
df = pd.DataFrame(array_example,index=["a","b","c","d"],columns=["val1","va2","val3","val4"])
print(df)
