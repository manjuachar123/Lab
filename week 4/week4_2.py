import pandas as pd

# Load the Titanic dataset
titanic = pd.read_csv('train.csv')  # Adjust file path as needed

# Select relevant numerical columns
df = titanic[['Age', 'Fare', 'SibSp', 'Parch']].copy()

# Optionally, you can add the target variable (Survived) just like "class" in Iris


# Calculate covariance and correlation for numerical features
cov = df.iloc[:, 0:4].cov()
cor = df.iloc[:, 0:4].corr()

print("Covariance Matrix:\n", cov)
print("\nCorrelation Matrix:\n", cor)
