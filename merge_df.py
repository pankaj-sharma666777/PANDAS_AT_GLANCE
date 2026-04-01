import numpy as np
import pandas as pd

df1 =pd.DataFrame({'employee':['julia','marie','adam','nicole'],
                   'department':['DataScience','Web Development','DataScience','Cyber Security'],
                   'Year':['2005','2008','2011','2002']})
df2 = pd.DataFrame({'employee':['nicole','adam','julia','marie'],
                    'country':['canada','england','usa','germany' ],
                    'salary':['22000','16000','20000','17500']})

print(df1)





print("\ndf2\n")


print(df2)

print("\nconcatinating 2 dataframes\n")

# print(pd.concat([df1,df2]))
print("\nconcatinating 2 dataframes axis = 1\n")


# print(pd.concat([df1,df2],axis=1))

print("\nmerge function\n")

# print(pd.merge(df1,df2))

print("\nmerging left 2 dataframes\n")

print(pd.merge(df1,df2, on= 'employee',how='left'))

print("\nmerging right 2 dataframes\n")


print(pd.merge(df1,df2, on= 'employee',how='right'))