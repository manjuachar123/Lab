import seaborn as sns
import matplotlib.pyplot as plt

titanic = sns.load_dataset('titanic')

sns.boxplot(x='age', y='sex', data=titanic)
plt.title("Age Distribution by Sex")
plt.xlabel("Age")
plt.ylabel("Sex")
plt.grid(True)
plt.show()
