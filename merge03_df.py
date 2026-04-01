import numpy as np
import pandas as pd



df1 =pd.DataFrame({'employee':['julia','marie','adam','nicole'],
                   'department':['DataScience','Web Development','DataScience','Cyber Security'],
                   'Year':['2005','2008','2011','2002']})


df2 = pd.DataFrame({'employee':['nicole','adam','julia','marie'],
                    'country':['canada','england','usa','germany' ],
                    'salary':['22000','16000','20000','17500']})
print("\n\n")
print("\n\n")
print("\n\n")

df3 =pd.merge(df1,df2)

print("\ndf3\n")

print(df3)

df4 = pd.DataFrame({'employee':['julia','alex','adam','kayra'],
                    'department':['DataScience','Web Development','DataScience','Cyber Security'],
                    'university':['harvard','hamburg','oxford','metu']})


print("\ndf4\n")

print(df4)


print("\nmerge df3,df4 on employee,department\n")

print(pd.merge(df3,df4,on = ['employee','department']))


print("\nouter merge df3,df4 on employee,department\n")

print(pd.merge(df3,df4,on = ['employee','department'],how='outer'))

print("\nleft\n")

print(pd.merge(df3,df4,on = ['employee','department'],how='left'))


print("\nright\n")

print(pd.merge(df3,df4,on = ['employee','department'],how='right'))