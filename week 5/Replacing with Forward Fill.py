import pandas as pd 
import numpy as np 

test = pd.Series(range(6)) 
test.loc[2:4] = np.nan 
print("Before Replacing:\n",test)
test.fillna(method='ffill', inplace=True)
print("After Replacing:\n",test)
