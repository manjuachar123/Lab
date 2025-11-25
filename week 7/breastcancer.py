import pandas as p 
from sklearn.metrics import r2_score 
from sklearn.model_selection import train_test_split 
 
# Breast cancer dataset  
data = p.read_csv("breast-cancer.csv") 
data.info() 
data.dropna(axis=0)
from sklearn.model_selection import train_test_split 

if data['diagnosis'].dtype == object:
    data['diagnosis'] = data['diagnosis'].map({'M': 1, 'B': 0})

X = data.drop('diagnosis', axis=1)   
y = data['diagnosis'] 
x_train, x_test, y_train, y_test = train_test_split(X, y, test_size=0.3, 
random_state=42) 
print("Train set:", x_train.shape, y_train.shape) 
print("Test set:", x_test.shape, y_test.shape)

from sklearn.tree import DecisionTreeRegressor 
model=DecisionTreeRegressor() 
model.fit(x_train,y_train) 
y_pred=model.predict(x_test) 
 
print("\nAccuracy of the model using Decision tree regression algorithm is ",r2_score(y_test,y_pred)) 
 
from sklearn.ensemble import RandomForestRegressor 
model1 = RandomForestRegressor() 
model1.fit(x_train,y_train) 
y_pred1 = model1.predict(x_test) 
print("\nAccuracy of the model using Random forest regression algorithm is ",r2_score(y_test,y_pred1)) 
 
from sklearn.svm import SVR 
model2 = SVR(kernel='rbf') 
model2.fit(x_train,y_train) 
y_pred2 = model2.predict(x_test) 
print("\nAccuracy of the model using Support vector regression algorithm is ",r2_score(y_test,y_pred2))