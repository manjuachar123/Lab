import pandas as pd

# Creating sample DataFrame
df = pd.DataFrame({
    'ID': [1, 2, 3],
    'Maths': [90, 85, 82],
    'Science': [88, 79, 91],
    'English': [93, 89, 84]
})

print("Original DataFrame:")
print(df)

# 🔁 Pivot (reshape without aggregation)
# First, we melt it into long format
df_melted = pd.melt(df, id_vars=['ID'], value_vars=['Maths', 'Science', 'English'],
                    var_name='Subject', value_name='Marks')

print("\nMelted DataFrame:")
print(df_melted)

# Now pivot it back to wide format
df_pivoted = df_melted.pivot(index='ID', columns='Subject', values='Marks')

print("\nPivoted DataFrame:")
print(df_pivoted)
