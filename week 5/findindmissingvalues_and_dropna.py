import pandas as p 
import numpy as n
df=p.read_csv("Iris.csv") 
info=df.info() 
#detecting missing values 
print("is_na:",df.isna().head(10)) 
print("Count of all Missing values:",df.isna().sum())

print("Replacing all NaN values with -1 ")
df=df.replace({n.nan:-1})
print(df.isna().sum())

#drops Entier row data if as nan values in any coloumn 
info=df.info() 
df=df.dropna(axis=0) 
#OR 
#df=df.drop(columns=df.columns[df.isnull().any()]) print('\n\nAfter Droping:\n') 
df.info() 


