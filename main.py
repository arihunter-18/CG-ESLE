"""
COVID-19 Data Visualization Project - Main Entry Point
Run this script to execute the complete pipeline
"""

import os
import sys
from data_loader import download_dataset, load_and_preprocess_data

def main():
    """
    Main execution function
    Downloads data, preprocesses it, and prompts user for visualization choice
    """
    
    print("=" * 60)
    print("COVID-19 Data Visualization Project")
    print("=" * 60)
    print()
    
    # Step 1: Download and preprocess data
    if not os.path.exists('preprocessed_data.csv'):
        print("Step 1: Downloading and preprocessing data...")
        csv_file = download_dataset()
        
        if not csv_file:
            print("Error: Failed to download dataset")
            return
        
        # Allow user to choose countries
        print("\nDefault countries: US, India, Brazil")
        custom = input("Would you like to use different countries? (y/n): ").strip().lower()
        
        if custom == 'y':
            print("\nEnter country names separated by commas")
            print("Example: US, India, Brazil, United Kingdom")
            country_input = input("Countries: ").strip()
            countries = [c.strip() for c in country_input.split(',')]
        else:
            countries = ['US', 'India', 'Brazil']
        
        filtered_data = load_and_preprocess_data(csv_file, countries=countries)
        filtered_data.to_csv('preprocessed_data.csv', index=False)
        print("\nData preprocessing complete!")
    else:
        print("Found existing preprocessed data. Skipping download.")
        print("(Delete preprocessed_data.csv to re-download)")
    
    print("\n" + "=" * 60)
    print("Choose Visualization Type:")
    print("=" * 60)
    print("1. Matplotlib Animation (static animation with GIF output)")
    print("2. Plotly Interactive (web-based interactive animation)")
    print("3. Both")
    print("4. Exit")
    print()
    
    choice = input("Enter your choice (1-4): ").strip()
    
    if choice == '1':
        print("\nLaunching Matplotlib animation...")
        import matplotlib_animation
        # The module will run automatically
        
    elif choice == '2':
        print("\nLaunching Plotly interactive visualization...")
        import plotly_animation
        # The module will run automatically
        
    elif choice == '3':
        print("\nLaunching both visualizations...")
        print("\nFirst: Matplotlib animation...")
        import matplotlib_animation
        print("\nNext: Plotly interactive visualization...")
        import plotly_animation
        
    elif choice == '4':
        print("Exiting...")
        return
    
    else:
        print("Invalid choice. Please run again and select 1-4.")
    
    print("\n" + "=" * 60)
    print("Visualization complete!")
    print("=" * 60)

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nProcess interrupted by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\nAn error occurred: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

