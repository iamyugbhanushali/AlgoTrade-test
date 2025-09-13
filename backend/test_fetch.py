from data_service import fetch_data

# Test with AAPL
df = fetch_data("AAPL", "2020-01-01", "2020-01-10", "1d")

print(df.head())          # shows first few rows
print(df.columns)         # check column names
print(df.shape)           # number of rows, cols
