import pandas as p
df=p.read_csv("train.csv") 
 
print("Before Replacing:\n\n",df['Age'].head(7))
print("Mode value:",df['Age'].mode())
df['Age'] = df['Age'].fillna(df['Age'].mode()[0]) 

print("Before Replacing:\n\n",df['Age'].head(7))
