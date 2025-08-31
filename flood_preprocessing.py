import pandas as pd

# Load dataset
df = pd.read_csv("flood_data.csv")

# Show first 5 rows
print("First 5 rows of dataset:")
print(df.head())

# Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Fill missing values with median
df = df.fillna(df.median(numeric_only=True))

# Save cleaned dataset
df.to_csv("clean_flood_data.csv", index=False)
print("\n✅ Data preprocessing completed. Cleaned file saved as clean_flood_data.csv")
