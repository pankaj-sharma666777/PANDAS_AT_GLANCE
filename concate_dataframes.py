import numpy as np
import pandas as pd
df1 = pd.DataFrame({'X': ['X0','X1','X2','X3'],
                    'Y': ['Y0','Y1','Y2','Y3'],
                    'Z': ['Z0','Z1','Z2','Z3'],
                    'T': ['T0','T1','T2','T3']})

df2 = pd.DataFrame({'X': ['X4','X5','X6','X7'],
                    'Y': ['Y4','Y5','Y6','Y7'],
                    'Z': ['Z4','Z5','Z6','Z7'],
                    'T': ['T4','T5','T6','T7']})

df3 = pd.DataFrame({'X': ['X8','X9','X10','X11'],
                    'Y': ['Y8','Y9','Y10','Y11'],
                    'Z': ['Z8','Z9','Z10','Z11'],
                    'T': ['T8','T9','T10','T11']})

print(df1)

print("\ndf2\n")

print(df2)

print("\ndf3\n")

print(df3)
print("\n\n")


print(pd.concat([df1,df2,df3]))






print(pd.concat([df1,df2,df3],ignore_index=True))

print("\ncolumns of df1\n")

print(df1.columns)

print("\ncolumns of df2\n")

print(df2.columns)

print("\nchanging the column of df2\n")

df2.columns = ['X','Y','Z','A',]

print(df2.columns)



print(pd.concat([df1,df2],ignore_index=True))

print("\n\n")

print("\ninner join of the two\n")



print(pd.concat([df1,df2],ignore_index=True,join = 'inner'))

print("\n\n")



print("\nwhen axis =1\n")


print(pd.concat([df1,df2,df3], axis=1))