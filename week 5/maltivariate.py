#from sklearn.datasets import load_diabetes 
import matplotlib.pyplot as m 
import seaborn as s 

import pandas as pd 
df = pd.read_csv('Iris.csv') 
 
m.figure(figsize=(18,10)) 
s.boxplot(data=df) 
m.title('Multivariate Outliers') 
m.ylabel('Values') 
m.show()