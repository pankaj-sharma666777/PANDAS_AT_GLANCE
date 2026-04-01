import numpy as np 
import pandas as pd
inside = ["classA","classB","classC","classA","classB","classC"]
outside = ["school1","school1","school1","school2","school2","school2"]

zip(outside,inside)
multi_index = list(zip(outside,inside))
print(multi_index)
hier_index = pd.MultiIndex.from_tuples(multi_index)
print(hier_index)
np.random.seed(101)
df = pd.DataFrame(np.random.randint(70,100,size=(6,2)),index =hier_index, columns = ["1st_semester","2nd_semester"])
print(df)
print(f"\n\n{df["1st_semester"]}")
print(f"\ndatatype is\n{type(df["1st_semester"])}")
print(f"\n\n{df[["1st_semester"]]}")
print(f"\ndatatype is\n{type(df[["1st_semester"]])}")
print(f"\ndatatype is\n{df[["2nd_semester"]]}")
print(f"\ndatatype is\n{type(df[["2nd_semester"]])}")

print(f"\nschool1 info\n{df.loc["school1"]}")
print(f"\nclassB of school1 info\n{df.loc["school1"].loc["classB"]}")
print(f"\ndatatype is\n{type(df.loc["school1"].loc["classB"])}")
print(f"\nclassB of school1 info\n{df.loc["school1"].loc[["classB"]]}")
print(f"\nthe datatype is \n{type(df.loc["school1"].loc[["classB"]])}")
print(df.index)
print(df.index.names)
df.index.names = ["school","class"]
print(f"\n\n{df}")
print(f"\n\n{df.xs("school2")}")
print(f"\n\n{df.xs(("school2","classA"))}")
print(f"\n\n{df.xs(("school2","classA"),level=[0, 1])}")
print(df.xs("classA" , level = "class"))
print(df.xs("classA" , level = 1))