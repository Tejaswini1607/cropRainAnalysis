import pandas as pd

# Load datasets
crop_df = pd.read_csv("RS_Session_258_AU_1133_1.csv")
rain_df = pd.read_csv("Rainfalldistrict_2.csv")

# Preview data
print("Crop Data Preview:")
print(crop_df.head())

print("\nRainfall Data Preview:")
print(rain_df.head())

# Clean data
crop_df.dropna(inplace=True)
rain_df.dropna(inplace=True)
rain_df.drop_duplicates(inplace=True)

# Try to convert numeric columns (update column names based on output)
for col in crop_df.columns:
    crop_df[col] = pd.to_numeric(crop_df[col], errors="ignore")
for col in rain_df.columns:
    rain_df[col] = pd.to_numeric(rain_df[col], errors="ignore")

print("\nCleaned Crop Data Info:")
print(crop_df.info())

print("\nCleaned Rainfall Data Info:")
print(rain_df.info())
