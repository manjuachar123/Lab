import pandas as p
df=p.read_csv("train.csv") 
 
print("Before Replacing:\n\n",df['Age'].head(7))
print("Median value:",df['Age'].median())
df['Age'] = df['Age'].fillna(df['Age'].median()) 

print("Before Replacing:\n\n",df['Age'].head(7))