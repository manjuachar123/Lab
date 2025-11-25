import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset (make sure train.csv is in the same folder)
df = pd.read_csv("auto.csv")

# Bar plot: Number of passengers by class
class_counts = df['cylinders'].value_counts().sort_index()
plt.bar(['8', '6', '4'], class_counts)
plt.title('distrubtion of number of cylinders in car')
plt.xlabel('cylinders')
plt.ylabel('Number of Cars')
plt.show()
