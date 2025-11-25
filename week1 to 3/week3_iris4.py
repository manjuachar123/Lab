import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv('Iris.csv')

species_counts = df['species'].value_counts()
print(df)

plt.pie(species_counts.values, labels=species_counts.index)
plt.title('Distribution of Iris Species')
plt.show()
