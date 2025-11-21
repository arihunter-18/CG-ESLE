"""
COVID-19 Data Loader and Preprocessor
Downloads and processes Johns Hopkins CSSE COVID-19 time series data
"""

import pandas as pd
import requests
import os

# URL for the Johns Hopkins dataset
DATA_URL = 'https://raw.githubusercontent.com/CSSEGISandData/COVID-19/master/csse_covid_19_data/csse_covid_19_time_series/time_series_covid19_confirmed_global.csv'

def download_dataset(output_path='time_series_covid19_confirmed_global.csv'):
    """
    Downloads the COVID-19 dataset from Johns Hopkins GitHub
    """
    print("Downloading dataset from Johns Hopkins CSSE...")
    try:
        response = requests.get(DATA_URL)
        response.raise_for_status()
        
        with open(output_path, 'wb') as f:
            f.write(response.content)
        
        print(f"Dataset downloaded successfully to {output_path}")
        return output_path
    except Exception as e:
        print(f"Error downloading dataset: {e}")
        return None

def load_and_preprocess_data(csv_path, countries=['US', 'India', 'Brazil']):
    """
    Loads the CSV and transforms it from wide to long format
    Aggregates data by country and date
    """
    print("Loading dataset...")
    data = pd.read_csv(csv_path)
    
    # Show basic info about the dataset
    print(f"Dataset shape: {data.shape}")
    print(f"Columns: {data.columns.tolist()[:10]}...")  # show first 10 columns
    
    # Convert from wide to long format
    print("Converting to long format...")
    data_long = data.melt(
        id_vars=['Province/State', 'Country/Region', 'Lat', 'Long'],
        var_name='Date',
        value_name='Cases'
    )
    
    # Convert date strings to datetime
    data_long['Date'] = pd.to_datetime(data_long['Date'])
    
    # Aggregate by country and date (sum across provinces)
    print("Aggregating by country and date...")
    country_data = data_long.groupby(['Country/Region', 'Date'])['Cases'].sum().reset_index()
    
    # Filter for selected countries
    print(f"Filtering for countries: {countries}")
    filtered_data = country_data[country_data['Country/Region'].isin(countries)]
    
    # Sort by date for proper animation
    filtered_data = filtered_data.sort_values('Date')
    
    print(f"Preprocessed data shape: {filtered_data.shape}")
    print(f"Date range: {filtered_data['Date'].min()} to {filtered_data['Date'].max()}")
    
    return filtered_data

def get_available_countries(csv_path):
    """
    Returns list of all available countries in the dataset
    """
    data = pd.read_csv(csv_path)
    countries = sorted(data['Country/Region'].unique())
    return countries

if __name__ == '__main__':
    # Download dataset
    csv_file = download_dataset()
    
    if csv_file and os.path.exists(csv_file):
        # Load and preprocess
        filtered_data = load_and_preprocess_data(csv_file)
        
        # Save preprocessed data for quick access
        filtered_data.to_csv('preprocessed_data.csv', index=False)
        print("Preprocessed data saved to preprocessed_data.csv")
        
        # Show available countries
        print("\nSample of available countries:")
        countries = get_available_countries(csv_file)
        print(countries[:20])

