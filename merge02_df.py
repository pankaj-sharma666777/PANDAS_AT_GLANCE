import numpy as np
import pandas as pd



df1 =pd.DataFrame({'employee':['julia','marie','adam','nicole'],
                   'department':['DataScience','Web Development','DataScience','Cyber Security'],
                   'Year':['2005','2008','2011','2002']})


df2 = pd.DataFrame({'employee':['nicole','adam','julia','marie'],
                    'country':['canada','england','usa','germany' ],
                    'salary':['22000','16000','20000','17500']})


df3 = pd.DataFrame({'manager': ['abrahm','joseph','kayra'],
                   'department': ['Web Development','Cyber Security','DataScience']})

print(df3)

print("\ndf2\n")

print(df2)

print("\ndf1\n")

print(df1)

df4 = pd.merge(df1,df2)
print("\ndf4\n")

print(df4)
print("\nright join of df4,df3 on department\n")

print(pd.merge(df4,df3, on= 'department',how='right'))


print("\nleft join of df4,df3 on department\n")

print(pd.merge(df4,df3, on= 'department',how='left'))