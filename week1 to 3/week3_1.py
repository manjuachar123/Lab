import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv('train.csv')  

Gender = df['Gender'].unique()
for sp in Gender:
    subset = df[df['Gender'] == sp]
    plt.scatter(subset['Fare'], subset['Age'], label=sp)  # Ensure these column names exist in your CSV

plt.title('Male vs female')
plt.xlabel('Fare')
plt.ylabel('Passenger Age')
plt.legend()
plt.show()
