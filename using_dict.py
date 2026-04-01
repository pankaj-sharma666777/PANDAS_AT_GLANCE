import pandas as pd

dictionary = {"ferrari":334.7,"porche":33.7,"lamborghini":349}

print(pd.Series(data = dictionary))
series_1 = pd.Series(data = dictionary)

print(series_1)

variable = pd.Series(data=dictionary,index={"porche","bugatti","ferrari"})

print(f"\n variable \n{variable}")

