# Preprocessing 
import pandas as p 
da=p.read_csv("dhoni1.csv") 
da.info() 
 
#PRE_PROCESSING 
miss=da.isna().sum() 
print("\nMissing Values:\n",miss) 
da.dropna(inplace=True) 
print("\nMissing Values:\n",da.isna().sum())

#Data Exploration
import matplotlib.pyplot as m 
import seaborn as s 
m.figure(figsize=(18,10)) 
s.histplot(da['Runs'], bins=15, kde=True) 
m.title('Distribution of Runs Scored') 
m.show() 
m.figure(figsize=(18,10)) 
s.barplot(data=da,x='Year',y='Runs',palette='viridis') 
m.title('Batting Scores Over the Years') 
m.xlabel('Year');m.ylabel('Runs') 
m.xticks(rotation=45);m.show() 
m.figure(figsize=(18,10)) 
s.heatmap(data=da.corr(),annot=True,cmap='crest') 
m.title("Heatmap on DHONI's stats") 
m.show()

#Splitting
from sklearn.model_selection import train_test_split 
 
X = da.drop('Average', axis=1)   
y = da['Average'] 
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, 
random_state=42) 
print("Train set:", X_train.shape, y_train.shape) 
print("Test set:", X_test.shape, y_test.shape)