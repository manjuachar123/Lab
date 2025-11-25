import seaborn as sns 
import matplotlib.pyplot as plt 

# Load the Titanic dataset 
titanic = sns.load_dataset("titanic")

# Univariate analysis: Mean Age of survivors vs non-survivors
mean_age = titanic.groupby("survived")["age"].mean()
plt.pie(mean_age, labels=["Not Survived", "Survived"], autopct='%1.1f%%', colors=sns.color_palette("Set3"))
plt.title("Composition of Mean Age by Survival Status")
plt.show()

# Multivariate analysis: Reducing the dataset to count of 40
titanic_sample = titanic.head(40)

# Group data by class and calculate the mean of numeric variables
class_data = titanic_sample.groupby("class")[["age", "fare"]].mean()

# Create a stacked bar chart
class_data.plot(kind="bar", stacked=True, colormap="Set3", figsize=(10, 6))

# Set labels and title
plt.title("Multivariate Composition of Titanic Passengers by Class")
plt.xlabel("Class")
plt.ylabel("Mean Value")

# Show the plot

plt.tight_layout()
plt.show() 
