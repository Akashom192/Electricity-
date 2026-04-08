import pandas as pd
import os

# Data lineage tracking: Start of preprocessing pipeline
# Source datasets: Ember monthly data, weather data, holiday data
# Target: Large-scale cleaned merged dataset for big data analysis

def load_dataset(file_path, file_name):
    """Load dataset with error handling and format validation."""
    try:
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"{file_name} not found at {file_path}")
        df = pd.read_csv(file_path)
        if df.empty:
            raise ValueError(f"{file_name} is empty or invalid format")
        return df
    except Exception as e:
        print(f"Error loading {file_name}: {str(e)}")
        raise

# Load datasets with error handling
ember_path = 'data/raw/india_monthly_full_release_long_format2.csv'
weather_path = 'data/raw/india_statewise_daily_climate_2019_2024_full.csv'
holiday_path = 'data/raw/india_holidays_2019_2023.csv'

ember_df = load_dataset(ember_path, "Ember data")
weather_df = load_dataset(weather_path, "Weather data")
holiday_df = load_dataset(holiday_path, "Holiday data")

# Data Profiling & Exploration: Initial assessment
print("Initial Data Shapes:")
print(f"Ember: {ember_df.shape}, Weather: {weather_df.shape}, Holidays: {holiday_df.shape}")
print("\nInitial Data Statistics:")
print(ember_df.describe())
print(weather_df.describe())
print(holiday_df.describe())
print("\nInitial Missing Values:")
print(ember_df.isnull().sum())
print(weather_df.isnull().sum())
print(holiday_df.isnull().sum())

# Clean and prepare (convert dates to datetime)
ember_df['Date'] = pd.to_datetime(ember_df['Date'])
weather_df['Date'] = pd.to_datetime(weather_df['Date'])
holiday_df['Date'] = pd.to_datetime(holiday_df['Date'])

# Enhanced Validation: Cross-check date ranges and states
if not (ember_df['Date'].min() <= weather_df['Date'].min() and ember_df['Date'].max() >= weather_df['Date'].max()):
    print("Warning: Date ranges between Ember and Weather datasets are misaligned")
if not set(ember_df['State'].unique()).issubset(set(weather_df['State'].unique())):
    print("Warning: Not all states in Ember are present in Weather data")

# Add a monthly period column and group by it
weather_df['Month_Period'] = weather_df['Date'].dt.to_period('M')
weather_monthly = weather_df.groupby(['State', 'Month_Period']).mean().reset_index()

# Convert Month_Period back to datetime for the Date column
weather_monthly['Date'] = weather_monthly['Month_Period'].dt.to_timestamp()
weather_monthly = weather_monthly.drop(columns=['Month_Period'])

# Merge with Ember (on State, Date) - Use outer join to retain all rows
merged_df = pd.merge(ember_df, weather_monthly, on=['State', 'Date'], how='outer')

# Extend holidays to 2024-2025 (manual addition as example)
holiday_df_extended = holiday_df.copy()
# Add 2024-2025 holidays (example, adjust with real data)
holiday_df_extended = pd.concat([holiday_df_extended, pd.DataFrame({
    'Date': ['2024-01-26', '2024-03-13', '2025-01-26', '2025-03-05'],
    'Holiday': ['Republic Day 2024', 'Holi 2024', 'Republic Day 2025', 'Holi 2025']
})])
holiday_df_extended['Date'] = pd.to_datetime(holiday_df_extended['Date'])
holiday_df_extended['is_holiday'] = 1

# Add holiday flag (simplified)
merged_df = pd.merge(merged_df, holiday_df_extended[['Date', 'is_holiday']], on='Date', how='left')
merged_df['is_holiday'] = merged_df['is_holiday'].fillna(0)

# Complete Cleaning
# 1. Handle missing values comprehensively
# Business rule: Missing Value assumed 0 for inactive periods
merged_df['Value'] = merged_df['Value'].fillna(0)
merged_df['YoY absolute change'] = merged_df['YoY absolute change'].fillna(0)
merged_df['YoY % change'] = merged_df['YoY % change'].fillna(0)

for column in ['Avg_Temp_C', 'Rainfall_mm', 'Rel_Humidity_%']:
    # Fill with state-month average (transformation logic: preserve local patterns)
    merged_df[column] = merged_df.groupby(['State', merged_df['Date'].dt.to_period('M')])[column].transform(lambda x: x.fillna(x.mean()))
    # Fallback to state average
    merged_df[column] = merged_df.groupby('State')[column].transform(lambda x: x.fillna(x.mean()))
    # Final fallback to overall mean
    merged_df[column] = merged_df[column].fillna(merged_df[column].mean())

# 2. Validate data (remove invalid values)
# Business rule: Ensure physical plausibility
merged_df = merged_df[merged_df['Value'] >= 0]
merged_df = merged_df[merged_df['Rel_Humidity_%'].between(0, 100)]
merged_df = merged_df[merged_df['Rainfall_mm'] >= 0]

# 3. Normalize units (create consumption proxy)
# Business rule: Convert GWh to MU with ~15% loss adjustment
merged_df['Consumption_Proxy_MU'] = merged_df.apply(
    lambda row: row['Value'] * 0.85 if row['Unit'] == 'GWh' else 0, axis=1
)

# 4. Keep all data (no filtering on Category/Subcategory/Unit)
# Retain full variety for big data analysis

# Data Profiling & Exploration: Post-cleaning assessment
print("\nPost-Cleaning Data Shape:", merged_df.shape)
print("Post-Cleaning Missing Values:\n", merged_df.isnull().sum())
print("Post-Cleaning Statistics:\n", merged_df.describe())

# Data quality metrics
total_rows = len(merged_df)
missing_percent = (merged_df.isnull().sum() / total_rows * 100).round(2)
print("\nData Quality Metrics (Missing %):\n", missing_percent)

# Save cleaned data
output_path = 'data/processed/cleaned_merged_data_monthly.csv'
os.makedirs(os.path.dirname(output_path), exist_ok=True)  # Ensure directory exists
merged_df.to_csv(output_path, index=False)
print("Complete preprocessing and cleaning done!")