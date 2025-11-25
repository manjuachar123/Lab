import pandas as pd

# Sample time series data
data = {
    'Date': pd.date_range(start='2023-01-01', periods=7, freq='D'),
    'Temperature': [30, 32, 31, 29, 35, 34, 33]
}
df = pd.DataFrame(data)

# Set 'Date' as index
df.set_index('Date', inplace=True)

# Resample to weekly frequency and compute mean temperature
weekly_avg = df.resample('W').mean()

# Display result
print("Weekly Average Temperature:")
print(weekly_avg)
