import pandas as pd

# 1️⃣ Create a time series with daily data
date_range = pd.date_range(start='2023-01-01', periods=7, freq='D')
df = pd.DataFrame({
    'Date': date_range,
    'Temperature': [30, 32, 31, 29, 35, 34, 33]
})

# Display the DataFrame
print("Original DataFrame:")
print(df)

# 2️⃣ Shift Operation — add previous day's temperature (lag feature)
df['Prev_Temp'] = df['Temperature'].shift(1)

# 3️⃣ Resample Operation — compute weekly average temperature
df.set_index('Date', inplace=True)
weekly_avg = df.resample('W').mean()

# Display the results
print("\nDataFrame with Lag Feature:")
print(df)

print("\nWeekly Average Temperature:")
print(weekly_avg)
