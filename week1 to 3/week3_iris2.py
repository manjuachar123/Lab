import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('Iris.csv')
print(df)

species_counts = df['species'].value_counts()

plt.bar(species_counts.index, species_counts.values)
plt.title('Number of Samples per Species')
plt.xlabel('Species')
plt.ylabel('Count')
plt.show()

