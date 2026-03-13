import pandas as pd

# Read the CSV files
df_info = pd.read_csv('games_info.csv')
df_pricing = pd.read_csv('games_pricing.csv')
df_reviews = pd.read_csv('games_reviews.csv')

# Rename columns for clarity
df_info.rename(columns={
    'AppID': 'Game_Name',
    'Name': 'Release_Date',
    'Developers': 'Developers',
    'Publishers': 'Publishers',
    'Genres': 'Genres',
    'Categories': 'Categories'
}, inplace=True)

df_pricing.rename(columns={
    'AppID': 'Game_Name',
    'Required age': 'Price',
    'Price': 'Discount',
    'DiscountDLC count': 'DLC_Count'
}, inplace=True)

df_reviews.rename(columns={
    'AppID': 'Game_Name',
    'Release date': 'Release_Date_Reviews'  # To distinguish from info
}, inplace=True)

# Normalize game names for merging (lowercase, strip spaces)
df_info['Game_Name_Norm'] = df_info['Game_Name'].str.lower().str.strip()
df_pricing['Game_Name_Norm'] = df_pricing['Game_Name'].str.lower().str.strip()
df_reviews['Game_Name_Norm'] = df_reviews['Game_Name'].str.lower().str.strip()

# Merge the dataframes
merged_df = df_info.merge(df_pricing, on='Game_Name_Norm', how='outer', suffixes=('_info', '_pricing'))
merged_df = merged_df.merge(df_reviews, on='Game_Name_Norm', how='outer', suffixes=('', '_reviews'))

# Drop the normalized columns
merged_df.drop(columns=['Game_Name_Norm'], inplace=True)

# Handle duplicate columns, e.g., Release_Date
# Prefer Release_Date from info, or from reviews if missing
merged_df['Release_Date'] = merged_df['Release_Date'].fillna(merged_df['Release_Date_Reviews'])
merged_df.drop(columns=['Release_Date_Reviews'], inplace=True)

# Similarly for Game_Name, take from info
merged_df['Game_Name'] = merged_df['Game_Name_info'].fillna(merged_df['Game_Name_pricing']).fillna(merged_df['Game_Name'])

# Drop extra Game_Name columns
merged_df.drop(columns=['Game_Name_info', 'Game_Name_pricing'], inplace=True)

# Clean up data types
# Price to float
merged_df['Price'] = pd.to_numeric(merged_df['Price'], errors='coerce')

# Discount to int
merged_df['Discount'] = pd.to_numeric(merged_df['Discount'], errors='coerce').astype('Int64')

# DLC_Count to int
merged_df['DLC_Count'] = pd.to_numeric(merged_df['DLC_Count'], errors='coerce').astype('Int64')

# Reviews columns to appropriate types
numeric_cols = ['Positive', 'Negative', 'User score', 'Metacritic score', 'Estimated owners', 'Peak CCU', 'Recommendations', 'Achievements']
for col in numeric_cols:
    merged_df[col] = pd.to_numeric(merged_df[col], errors='coerce').astype('Int64')

# Parse Release_Date to datetime
merged_df['Release_Date'] = pd.to_datetime(merged_df['Release_Date'], errors='coerce')

# Reorder columns for better structure
column_order = [
    'Game_Name', 'Release_Date', 'Developers', 'Publishers', 'Genres', 'Categories',
    'Price', 'Discount', 'DLC_Count',
    'Positive', 'Negative', 'User score', 'Metacritic score', 'Estimated owners', 'Peak CCU', 'Reviews', 'Recommendations', 'Achievements'
]
merged_df = merged_df[column_order]

# Remove duplicates if any (based on Game_Name)
merged_df.drop_duplicates(subset='Game_Name', keep='first', inplace=True)

# Reset index
merged_df.reset_index(drop=True, inplace=True)

# Save the merged dataset
merged_df.to_csv('merged_games_dataset.csv', index=False, date_format='%Y-%m-%d')

print("Merged dataset saved to merged_games_dataset.csv")
print("Shape:", merged_df.shape)
print("Columns:", list(merged_df.columns))