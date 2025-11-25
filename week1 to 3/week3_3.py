import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("train.csv")
survivor_data = df.groupby(['Pclass', 'Survived']).size().unstack()
plt.plot(survivor_data.index, survivor_data[0])
plt.plot(survivor_data.index, survivor_data[1])
plt.title('Survivors vs Non-Survivors by Class')
plt.xlabel('Pclass')
plt.ylabel('Number of Passengers')
plt.legend()
plt.show()
