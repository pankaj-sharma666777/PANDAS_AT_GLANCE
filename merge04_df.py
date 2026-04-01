import numpy as np
import pandas as pd



df1 =pd.DataFrame({'employee':['julia','marie','adam','nicole'],
                   'department':['DataScience','Web Development','DataScience','Cyber Security'],
                   'Year':['2005','2008','2011','2002']})


df2 = pd.DataFrame({'employee':['nicole','adam','julia','marie'],
                    'country':['canada','england','usa','germany' ],
                    'salary':['22000','16000','20000','17500']})

df3 = pd.merge(df1,df2)
print("\ndf3\n")
print(df3)
print("\ndf5\n")

df5 = pd.DataFrame({'member':['george','marie','nicole','donald'],
                    'family_member':['4','5','1','3']})

print(df5)

print("\ndf3,df5,left->employee,right->member,outer")
print(pd.merge(df3,df5, left_on= 'employee',right_on= 'member',how='outer'))

print("\ndf3,df5,left->employee,right->member,left")

print(pd.merge(df3,df5, left_on= 'employee',right_on= 'member',how='left'))

print("\ndf3,df5,left->employee,right->member,right")

print(pd.merge(df3,df5, left_on= 'employee',right_on= 'member',how='right'))




