import pandas as pd

example = pd.Series([10,20,30,40,50,60,70])

print(f"\nseries \n{example}")
print(f"\naxes information \n{example.axes}")
print(f"\ndatatype \n{example.dtype}")
print(f"\ntotal no. of element \n{example.size}")
print(f"\nno. of dimension\n{example.ndim}")
print(f"\nfirst five element \n{example.head()}")
print(f"\nfirst 3 element \n{example.head(3)}")
print(f"\nlast  five element \n{example.tail()}")
print(f"\nlast 3 rows element \n{example.tail(3)}")
