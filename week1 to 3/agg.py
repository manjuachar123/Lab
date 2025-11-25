# Simple example of using aggregation functions on a DataFrame

import pandas as pd

# Creating the DataFrame
df = pd.DataFrame([
    [9, 4, 8, 9],
    [8, 10, 7, 6],
    [7, 6, 8, 5]
], columns=['Maths', 'English', 'Science', 'History'])

# Display the DataFrame
print(df)

# Applying aggregation functions
print(df.agg(['sum', 'min', 'max', 'mean', 'median', 'std', 'count', 'size']))

