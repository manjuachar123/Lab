import missingno as ms 
import pandas as p
import matplotlib.pyplot as m

ti_da=p.read_csv("Iris.csv") 
 
#Box Plot 
ms.bar(ti_da) 
m.title("Missing values in Dataset") 
m.show() 
 
#Matrix Plot 
ms.matrix(ti_da) 
m.title('Missing Values Matrix Plot') 
m.show() 
 

 
#Imputing Missing value of Age column through Mean 
print("\n\SepalLengthCm column before imputing:\n") 
ti_da['SepalLengthCm'].info() 
ti_ag=ti_da['SepalLengthCm'].fillna(ti_da['SepalLengthCm'].mean()) 
print("\n\nAfter Imputing:\n") 
ti_ag.info() 