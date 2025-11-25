import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv('Iris.csv')  

species = df['species'].unique()
for sp in species:
    subset = df[df['species'] == sp]
    plt.scatter(subset['PetalLengthCm'], subset['PetalWidthCm'], label=sp)  # Ensure these column names exist in your CSV

plt.title('Petal Length vs Width by Species')
plt.xlabel('Petal Length (cm)')
plt.ylabel('Petal Width (cm)')
plt.legend()
plt.show()
