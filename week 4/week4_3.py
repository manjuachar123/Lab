import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

# Load the Titanic dataset
titanic = sns.load_dataset("titanic")

# Univariate
age_data = titanic["age"].dropna()  # Drop NaN values for age


sns.histplot(age_data, color="skyblue", bins=30)
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.title("Univariate Distribution of Age")
plt.show()

# Multivariate


# Plot age distribution by survival status
sns.boxplot(x="survived", y="age", data=titanic, ax=axes[0, 0])
axes[0, 0].set_title("Distribution of Age by Survival Status (0 = No, 1 = Yes)")

# Plot fare distribution by survival status
sns.boxplot(x="survived", y="fare", data=titanic, ax=axes[0, 1])
axes[0, 1].set_title("Distribution of Fare by Survival Status (0 = No, 1 = Yes)")

# Plot sibling/spouse count distribution by survival status
sns.boxplot(x="survived", y="sibsp", data=titanic, ax=axes[1, 0])
axes[1, 0].set_title("Distribution of Siblings/Spouses by Survival Status (0 = No, 1 = Yes)")

# Plot parent/child count distribution by survival status
sns.boxplot(x="survived", y="parch", data=titanic, ax=axes[1, 1])
axes[1, 1].set_title("Distribution of Parents/Children by Survival Status (0 = No, 1 = Yes)")

plt.tight_layout()
plt.show()
