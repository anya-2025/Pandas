#Create Frame

import pandas as pd
df=pd.DataFrame()
print(df)

#Create a DataFrame from lists
import pandas as pd
data=[1,2,3,4]
df=pd.DataFrame(data)
print(df)

output:
   0
0  1
1  2
2  3
3  4

#rows and columns
import pandas as pd
data=[['Trisha',10],['Ekta',12],['Heena',13]]
df=pd.DataFrame(data)
print(df)

output:
        0   1
0  Trisha  10
1    Ekta  12
2   Heena  13

#column name

import pandas as pd
data=[['Trisha',10],['Ekta',12],['Heena',13]]
df=pd.DataFrame(data,columns=['Name','Age'])
print(df)

output:
     Name  Age
0  Trisha   10
1    Ekta   12
2   Heena   13

#Create a dataframe from dict of ndarrays

import pandas as pd
data={'Name':['Mamta','Meena','Meera','Meetu'],'Age':[23,45,31,40]}
df=pd.DataFrame(data)
print(df)

output:
    Name  Age
0  Mamta   23
1  Meena   45
2  Meera   31
3  Meetu   40


#Another question
import pandas as pd
data={'Name':['Mamta','Meena','Meera','Meetu'],'Age':[23,45,31,40]}
df=pd.DataFrame(data,index=['Rank1','Rank2','Rank3','Rank4'])
print(df)

output:
        Name  Age
Rank1  Mamta   23
Rank2  Meena   45
Rank3  Meera   31
Rank4  Meetu   40

#with column name
import pandas as pd

d={'one':pd.Series([1,2,3],index=['a','b','c']),'two':pd.Series([1,2,3,4],index=['a','b','c','d'])}
df=pd.DataFrame(d)
print(df)

output:
   one  two
a  1.0    1
b  2.0    2
c  3.0    3
d  NaN    4

#
import pandas as pd

df=pd.DataFrame([[1,2],[3,2]],columns=['a','b'])
df2=pd.DataFrame([[0,4],[5,6]],columns=['a','b'])
df=df.append(df2)
df=df.drop(0)
print(df)

   a  b
1  3  2
1  5  6
