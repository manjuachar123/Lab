import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

# Load the dataset, assuming 'train.csv' is the Titanic dataset
titanic = pd.read_csv("train.csv")

# Set the figure size
plt.figure(figsize=(18, 10))

# Create grouped bar plots for Age and Fare by Survived status
plt.subplot(2, 2, 1)
sns.barplot(x="Survived", y="Age", data=titanic, palette="Set3")
plt.title("Average Age by Survival Status")

plt.subplot(2, 2, 2)
sns.barplot(x="Survived", y="Fare", data=titanic, palette="Set3")
plt.title("Average Fare by Survival Status")

plt.subplot(2, 2, 3)
sns.barplot(x="Survived", y="Pclass", data=titanic, palette="Set3")
plt.title("Average Pclass by Survival Status")

plt.subplot(2, 2, 4)
sns.barplot(x="Survived", y="SibSp", data=titanic, palette="Set3")
plt.title("Average SibSp by Survival Status")

# Adjust layout
plt.tight_layout()

# Show the plot
plt.show()
