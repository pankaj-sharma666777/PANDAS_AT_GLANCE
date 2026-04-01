import pandas as pd 
example = pd.Series(["+90","+49","+33", "+39","+46","+47"],index=["Turkey","Germany","france","italy","sweden","norway"])
print(example)
print(f"\ncountry code of grmany\n{example["Germany"]}")

print(example["france" : "sweden"])
print(f"\n2:5:2\n{example[2:5:2]}")
print(f"\n2:5\n{example[2:5]}")



