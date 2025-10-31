import pandas as pd

# Load data
crop_df = pd.read_csv("RS_Session_258_AU_1133_1.csv")
rain_df = pd.read_csv("Rainfalldistrict_2.csv")

# Clean column names
crop_df.columns = crop_df.columns.str.strip().str.lower()
rain_df.columns = rain_df.columns.str.strip().str.lower()

print("✅ Data Loaded Successfully")

# --- Step 1: Summarize rainfall ---
rain_summary = rain_df[['annual total (june 14 to may 15)actual']].mean().item()
print(f"\nAverage Annual Rainfall (across all districts): {rain_summary:.2f} mm")

# --- Step 2: Summarize crop production ---
crop_summary = crop_df['production (million tonnes)'].mean()
print(f"Average Crop Production (across all crops): {crop_summary:.2f} million tonnes")

# --- Step 3: Simple insight ---
if rain_summary > 1000:
    print("\n🌦️ Insight: Overall rainfall was sufficient; crop yields likely benefited.")
else:
    print("\n🌦️ Insight: Rainfall was below average; potential yield reduction.")

# --- Step 4: Save summary ---
summary_df = pd.DataFrame({
    "Average Annual Rainfall (mm)": [rain_summary],
    "Average Crop Production (million tonnes)": [crop_summary]
})
summary_df.to_csv("summary_crop_rainfall.csv", index=False)
print("\n💾 Summary saved as 'summary_crop_rainfall.csv'")
