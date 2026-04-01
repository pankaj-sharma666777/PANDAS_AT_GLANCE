import numpy as np
import pandas as pd

x =np.random.randint(10,50,size=6)
print(x)

y = np.random.randint(10,50,size=6)
z = np.random.randint(10,50,size=6)
t = np.random.randint(10,50,size=6)

dict_example = {"val1":x,"val2":y,"val3":z ,"val4":t}
print(dict_example)

df = pd.DataFrame(dict_example)
print(df)
