import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv('Iris.csv')

plt.plot(df['Id'], df['SepalLengthCm'])
plt.plot(df['Id'], df['SepalWidthCm'])

plt.title('Sepal Measurements')
plt.xlabel('Sample ID')
plt.ylabel('Length (cm)')
plt.legend()
plt.show()
