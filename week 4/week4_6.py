import seaborn as sns 
import pandas as pd 
import matplotlib.pyplot as plt 
 
df = sns.load_dataset('titanic') 
 
 
sns.pairplot(df, hue="survived") 

plt.show()
