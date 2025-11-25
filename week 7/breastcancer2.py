#Build decision tree-based model for Breast Cancer Wisconsin (diagnostic)  dataset.[Classifier]
import numpy as n 
import pandas as p 
import seaborn as s 
import matplotlib.pyplot as m 
from sklearn.metrics import r2_score 
from sklearn.tree import DecisionTreeClassifier 
from sklearn.model_selection import train_test_split 
from sklearn.metrics import accuracy_score,confusion_matrix 
 
data = p.read_csv("breast-cancer.csv") 
data.info() 
 
data.info()
M=data[data.diagnosis=="M"] 
B=data[data.diagnosis=="B"] 
 
m.title("Malignant vs Benign Tumor") 
m.xlabel("Radius Mean"); m.ylabel("Texture Mean") 
m.scatter(M.radius_mean,M.texture_mean,color='red',label='Malignant',alpha =1.0) 
m.scatter(B.radius_mean,B.texture_mean,color='black',label='Bengin',alpha= 1.0) 
m.legend(); m.show() 
 
data.diagnosis=[1 if i == "M" else 0 for i in data.diagnosis] 
x=data.drop(["diagnosis"],axis=1) 
y=data.diagnosis.values 
print(x)
print(y)
 
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.3,random_state=42) 
 
dt=DecisionTreeClassifier() 
dt.fit(x_train,y_train) 
y_pred=dt.predict(x_test) 
 
#Confusion Matrix 
cm = confusion_matrix(y_test,y_pred) 
s.heatmap(cm,annot=True,fmt='.2f',cmap="Blues") 
m.title("Confusion matrics ") 
m.show() 
print("Accuracy of the classifier model is",accuracy_score(y_test,y_pred))