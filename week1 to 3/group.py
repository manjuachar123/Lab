import pandas as pd

# Sample DataFrame
data = {
    'Department': ['IT', 'HR', 'IT', 'HR', 'Finance', 'Finance'],
    'Name': ['John', 'Amy', 'Robert', 'Alice', 'Tom', 'Jerry']
}
df = pd.DataFrame(data)

# Group by Department and get first and last
print(df.groupby('Department').agg(['first', 'last']))
