"""
Simple Example - Minimal COVID-19 Visualization
A basic script showing the core concepts without all the bells and whistles
"""

import pandas as pd
import matplotlib.pyplot as plt

def simple_visualization():
    """
    Creates a basic static line chart of COVID-19 cases
    This is the simplest possible implementation
    """
    
    # Check if we have preprocessed data
    try:
        print("Loading preprocessed data...")
        data = pd.read_csv('preprocessed_data.csv')
        data['Date'] = pd.to_datetime(data['Date'])
    except FileNotFoundError:
        print("Error: No preprocessed data found.")
        print("Please run 'python main.py' first to download and process data.")
        return
    
    # Create a simple plot
    plt.figure(figsize=(12, 6))
    
    # Plot each country
    for country in data['Country/Region'].unique():
        country_data = data[data['Country/Region'] == country]
        plt.plot(country_data['Date'], country_data['Cases'], label=country, linewidth=2)
    
    # Add labels and formatting
    plt.xlabel('Date', fontsize=12)
    plt.ylabel('Confirmed Cases', fontsize=12)
    plt.title('COVID-19 Confirmed Cases - Simple View', fontsize=14, fontweight='bold')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()
    
    # Save and show
    plt.savefig('simple_example.png', dpi=150)
    print("Chart saved to simple_example.png")
    plt.show()

if __name__ == '__main__':
    print("=" * 60)
    print("Simple COVID-19 Visualization Example")
    print("=" * 60)
    print("\nThis creates a basic static chart without animation.")
    print("For full features, use matplotlib_animation.py or plotly_animation.py\n")
    
    simple_visualization()

