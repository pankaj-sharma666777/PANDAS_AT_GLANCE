import numpy as np
import pandas as pd

df1 = pd.DataFrame({'X':['X0','X1','X2'],
                    'Y':['Y0','Y1','Y2']},
                    index=['A0','A1','A2'])

df2 = pd.DataFrame({'Z':['Z0','Z1','Z2'],
                    'T':['T0','T1','T2']},
                    index=['A0','A2','A3'])

print(df1)
print("\n\n")
print(df2)
print("\njoin\n")
print(df1.join(df2))

print("\ninnerjoin\n")
print(df1.join(df2,how='inner'))
print("\nouterjoin\n")
print(df1.join(df2,how='outer'))

print("\nrightjoin\n")
print(df1.join(df2,how='right'))


df3 = pd.DataFrame({'key':['X0','X2','X3','X4','X5','X6'],
                    'Y':['Y0','Y2','Y3','Y4','Y5','Y6']})

df4 = pd.DataFrame({'key': ['X0','X2','X3'],
                    'Z':   ['Z0','Z2','Z3']})

print("\n\n")
print(df3.join(df4, lsuffix= "left",rsuffix= "right"))

print("\n\n")
print(df3.set_index('key'))
print(df3.set_index('key').join(df4.set_index('key')))
