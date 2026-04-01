import pandas as pd
variable =pd.Series([8,3,6,5,1], index=["b","d","c","a","e"])

print(variable)
new_variable = variable.sort_index()
print(f"\nsort_index\n{new_variable}")
new_variable2 =variable.sort_values()

print(f"\nsorted by values  sort_value\n{new_variable2}")

print(variable)

print(variable.isin([6,1]))
print(variable[variable.isin([6,1])])
print(f"\nvariable.values \n{variable.values}")

print([i for i in variable.values])

print(f"\nvariable.values \n{variable.index}")

print([i for i in variable.index])

print(variable.items)
print(variable.items())
print(list(variable.items()))

for index,value in variable.items():
    print(index,"-",value)