import pandas as pd

print(pd.Series([10,20,30,40,50]))

list_data = [2,4,6,8,10]
list_index = ["a","b","c","d","e"]

variable =pd.Series(data=list_data,index=list_index,dtype="float")
print(f"\nvariable\n{variable}")



print(type(variable))

