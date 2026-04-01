import pandas as pd

list_example = [5,10,15,20,25]
print(list_example)
print(list_example)
print(pd.DataFrame(data=list_example,columns=["values"],dtype="float"))