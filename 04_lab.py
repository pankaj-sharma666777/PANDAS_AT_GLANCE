import pandas as pd

example = pd.Series(["world",100,5.8,False])
  
print(pd.Series(["world",100,5.8,False]))

print(f"\nat 0th index\n{example[0]}")
print(f"\nat 1st index\n{example[1]}")
print(f"\nat 2nd index\n{example[2]}")
print(f"\n datatype at 0th index\n{type(example[0])}")
print(f"\n datatype at 1st index\n{type(example[1])}")
print(f"\n datatype at 2nd index\n{type(example[2])}")
print(f"\n datatype at 3rd index\n{type(example[3])}")

print(pd.Series([sum,type,max]))

