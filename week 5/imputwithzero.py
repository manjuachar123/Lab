import pandas as p 
df=p.read_csv("Iris.csv") 
#Estimate and impute missing values 
#Filling it with some Arbitrary value here it is 0
print("Before Filling Null values:\n\n",df.isna().sum()) 
df=df.fillna(0) 
print("\n\nAfter Filling Null Values:\n\n",df.isna().sum())