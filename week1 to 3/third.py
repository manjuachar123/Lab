import pandas as pd

# Load the Excel file
file_path = "Book1.xlsx"
df = pd.read_excel(file_path)

# Step 1: Sort all step values
sorted_steps = df['Steps Walked'].sort_values().to_numpy()
print("Sorted steps:", sorted_steps)

# Step 2: Filter values > 9000 from sorted steps
steps_over_9000 = sorted_steps[sorted_steps > 9000]
print("Filtered steps > 9000:", steps_over_9000)

# Step 3: Add 2000 to all sorted step values
updated_all_steps = sorted_steps + 2000
print("All sorted steps after adding 2000:", updated_all_steps)
