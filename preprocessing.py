#=================================================================
# Convert old data files to desired format
#=================================================================

# import pandas as pd
# import glob
# import os

# # Set your folder path
# folder_path = "data_by_year"  # Replace with actual path

# # Find all CSV files matching pattern
# csv_files = glob.glob(os.path.join(folder_path, "*.csv"))

# # Process and save each file
# processed_files = []
# for file in csv_files:
#     df = pd.read_csv(file)
    
#     # Extract year from filename
#     year = os.path.basename(file).replace('.csv', '')
#     df['year'] = year
    
#     # Remove unwanted columns
#     cols_to_remove = ['code', 'logo', 'rank', 'region_ranking', 'score']
#     df = df.drop(columns=[col for col in cols_to_remove if col in df.columns])
    
#     # Remove "indicator_" prefix from column names
#     df.columns = [col.replace('indicator_', '') for col in df.columns]
    
#     # Reorder columns (only include existing ones)
#     desired_order = ['name', 'region', 'region_code', 'year', 'rank', 'score', 'Alumni', 'Award', 'HiCi', 'N&S', 'PUB', 'PCP']
#     available_columns = [col for col in desired_order if col in df.columns]
#     df = df[available_columns]
    
#     # Save processed file
#     processed_filename = f"{year}.csv"
#     processed_path = os.path.join(folder_path, processed_filename)
#     df.to_csv(processed_path, index=False)
#     processed_files.append(processed_path)
    
#     print(f"Processed and saved: {processed_filename}")

#=================================================================
# Convert scrapped metric file to desired format
#=================================================================

# import pandas as pd

# # Read the metric file
# file_path = "2025.csv"  # Replace with actual path
# df = pd.read_csv(file_path)

# # Pivot the data to get metrics as columns
# pivoted = df.pivot_table(
#     index=['university', 'country', 'year'], 
#     columns='metric', 
#     values='metric_score',
#     aggfunc='first'
# ).reset_index()

# # Flatten column names
# pivoted.columns.name = None

# # Rename columns to match desired format
# pivoted = pivoted.rename(columns={
#     'university': 'name',
#     'country': 'region_code' 
# })

# # Add region_code column (empty for now)
# pivoted['region'] = ''

# # Reorder columns to match desired format
# desired_columns = ['name', 'region', 'region_code', 'year', 'Alumni', 'Award', 'HiCi', 'N&S', 'PUB', 'PCP']
# available_columns = [col for col in desired_columns if col in pivoted.columns]
# final_df = pivoted[available_columns]

# # Save the converted file
# output_path = "converted_metrics.csv"
# final_df.to_csv(output_path, index=False)

# print(f"Converted file saved as: {output_path}")
# print("Columns:", list(final_df.columns))
# print(final_df.head())

#=================================================================
# Convert scrapped metric file to desired format 2
#=================================================================

# import pandas as pd
# import glob
# import os

# df = pd.read_csv("data_by_year/2025.csv")

# # ISO 2 country code to country name mapping
# code_to_country = {
#     'us': 'United States', 'ca': 'Canada', 'mx': 'Mexico', 'cr': 'Costa Rica', 'pr': 'Puerto Rico',
#     'gb': 'United Kingdom', 'ch': 'Switzerland', 'se': 'Sweden', 'nl': 'Netherlands', 'de': 'Germany',
#     'no': 'Norway', 'fr': 'France', 'dk': 'Denmark', 'it': 'Italy', 'fi': 'Finland', 'at': 'Austria',
#     'be': 'Belgium', 'ru': 'Russia', 'es': 'Spain', 'hu': 'Hungary', 'gr': 'Greece', 'ie': 'Ireland',
#     'cz': 'Czech Republic', 'pl': 'Poland', 'pt': 'Portugal', 'tr': 'Turkey', 'si': 'Slovenia',
#     'rs': 'Serbia', 'ee': 'Estonia', 'is': 'Iceland', 'hr': 'Croatia', 'ro': 'Romania',
#     'lu': 'Luxembourg', 'sk': 'Slovakia', 'lt': 'Lithuania', 'cy': 'Cyprus', 'bg': 'Bulgaria',
#     'ua': 'Ukraine', 'jp': 'Japan', 'sg': 'Singapore', 'tw': 'Taiwan', 'kr': 'South Korea',
#     'cn': 'China', 'hk': 'Hong Kong', 'il': 'Israel', 'in': 'India', 'sa': 'Saudi Arabia',
#     'my': 'Malaysia', 'ir': 'Iran', 'th': 'Thailand', 'mo': 'Macau', 'pk': 'Pakistan',
#     'lb': 'Lebanon', 'qa': 'Qatar', 'ae': 'United Arab Emirates', 'om': 'Oman', 'jo': 'Jordan',
#     'vn': 'Vietnam', 'au': 'Australia', 'nz': 'New Zealand', 'br': 'Brazil', 'ar': 'Argentina',
#     'cl': 'Chile', 'uy': 'Uruguay', 'co': 'Colombia', 'za': 'South Africa', 'eg': 'Egypt',
#     'ug': 'Uganda', 'tn': 'Tunisia', 'ng': 'Nigeria', 'et': 'Ethiopia', 'gh': 'Ghana', 'ma': 'Morocco'
# }

# df['region_code'] = df['region_code'].str.lower()


# if 'region' in df.columns:
#     missing_regions = df['region'].isna() | (df['region'] == '')
#     if missing_regions.any():
#         df.loc[missing_regions, 'region'] = df.loc[missing_regions, 'region_code'].map(code_to_country)

# df.to_csv("data_by_year/2025.csv", index=False)


#=================================================================
# Convert all files to desired format 3
#=================================================================

import pandas as pd
import glob
import os


# ISO 2 country code to continent mapping (lowercase to match your data)
country_code_to_continent = {
    # North America
    'us': 'North America', 'ca': 'North America', 'mx': 'North America', 'cr': 'North America',
    'pr': 'North America',
    
    # Europe
    'gb': 'Europe', 'ch': 'Europe', 'se': 'Europe', 'nl': 'Europe', 'de': 'Europe', 'no': 'Europe',
    'fr': 'Europe', 'dk': 'Europe', 'it': 'Europe', 'fi': 'Europe', 'at': 'Europe', 'be': 'Europe',
    'ru': 'Europe', 'es': 'Europe', 'hu': 'Europe', 'gr': 'Europe', 'ie': 'Europe', 'cz': 'Europe',
    'pl': 'Europe', 'pt': 'Portugal', 'tr': 'Europe', 'si': 'Europe', 'rs': 'Europe', 'ee': 'Europe',
    'is': 'Europe', 'hr': 'Europe', 'ro': 'Europe', 'lu': 'Europe', 'sk': 'Europe', 'lt': 'Europe',
    'cy': 'Europe', 'bg': 'Europe', 'ua': 'Europe',
    
    # Asia
    'jp': 'Asia', 'sg': 'Asia', 'tw': 'Asia', 'kr': 'Asia', 'cn': 'Asia', 'hk': 'Asia', 'il': 'Asia',
    'in': 'Asia', 'sa': 'Asia', 'my': 'Asia', 'ir': 'Asia', 'th': 'Asia', 'mo': 'Asia', 'pk': 'Asia',
    'lb': 'Asia', 'qa': 'Asia', 'ae': 'Asia', 'om': 'Asia', 'jo': 'Asia', 'vn': 'Asia',
    
    # Oceania
    'au': 'Oceania', 'nz': 'Oceania',
    
    # South America
    'br': 'South America', 'ar': 'South America', 'cl': 'South America', 'uy': 'South America',
    'co': 'South America',
    
    # Africa
    'za': 'Africa', 'eg': 'Africa', 'ug': 'Africa', 'tn': 'Africa', 'ng': 'Africa', 'et': 'Africa',
    'gh': 'Africa', 'ma': 'Africa'
}

# Set your folder path
folder_path = "data_by_year" 
# Find all CSV files matching pattern
csv_files = glob.glob(os.path.join(folder_path, "*.csv"))

# Process and save each file
processed_files = []
all_years_data = []

for file in csv_files:
    df = pd.read_csv(file)
    
    # Handle missing values by filling with 0
    ranking_columns = ['Alumni', 'Award', 'HiCi', 'N&S', 'PUB', 'PCP']
    df[ranking_columns] = df[ranking_columns].fillna(0)
    
    # Extract year from filename
    year = os.path.basename(file).replace('.csv', '')
    
    # Add continent column based on region_code (ISO 2 country codes)
    if 'region_code' in df.columns:
        df['continent'] = df['region_code'].map(country_code_to_continent)
        
        # Handle any unmapped country codes
        unmapped_codes = df[df['continent'].isna()]['region_code'].unique()
        if len(unmapped_codes) > 0:
            print(f"Warning: Unmapped region codes in {year}: {unmapped_codes}")
            df['continent'] = df['continent'].fillna('Unknown')
    
    # Calculate total score
    df['total_score'] = (
        df['Alumni'] * 0.10 +
        df['Award'] * 0.20 +
        df['HiCi'] * 0.20 +
        df['N&S'] * 0.20 +
        df['PUB'] * 0.20 +
        df['PCP'] * 0.10
    ).round(2)
    
    # Calculate rank based on total_score (highest score gets rank 1)
    df['rank'] = df['total_score'].rank(method='min', ascending=False).astype(int)
    
    # Add year column for the combined dataset
    df['year'] = year
    
    # Save updated file back to same location
    df.to_csv(file, index=False)
    print(f"Updated {file} with total_score, rank, and continent columns")
    
    # Add to combined dataset
    all_years_data.append(df)

# Create combined dataset with all years
if all_years_data:
    combined_df = pd.concat(all_years_data, ignore_index=True)
    
    # Save combined file
    combined_file_path = os.path.join(folder_path, "all_years_combined.csv")
    combined_df.to_csv(combined_file_path, index=False)
    
    print(f"\nCreated combined dataset: {combined_file_path}")
    print(f"Total records: {len(combined_df)}")
    print(f"Years included: {sorted(combined_df['year'].unique())}")
    
    if 'continent' in combined_df.columns:
        print(f"Continent distribution: {combined_df['continent'].value_counts().to_dict()}")

print("\nProcessing complete!")