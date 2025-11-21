"""
COVID-19 Animated Line Chart using Matplotlib
Creates an animated visualization showing the progression of COVID-19 cases over time
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.dates import DateFormatter
import os
from data_loader import download_dataset, load_and_preprocess_data

# Configuration
COUNTRIES = ['US', 'India', 'Brazil']
COLORS = {
    'US': 'blue',
    'India': 'orange',
    'Brazil': 'green'
}

# Animation parameters
FRAME_INTERVAL = 100  # milliseconds between frames
SKIP_FRAMES = 5  # skip every N frames for faster animation (set to 1 for all frames)

def create_animated_chart(filtered_data, save_path='covid_animation.gif'):
    """
    Creates an animated line chart showing COVID-19 case progression
    
    Computer Graphics Techniques Used:
    - Frame-based animation: Each frame shows cumulative data up to that date
    - Color mapping: Different colors distinguish countries visually
    - Dynamic axis scaling: Y-axis adjusts to accommodate growing case numbers
    - Date formatting: Custom formatting for readable x-axis labels
    """
    
    # Get unique dates for animation frames
    unique_dates = sorted(filtered_data['Date'].unique())
    
    # Skip frames for faster animation
    frame_dates = unique_dates[::SKIP_FRAMES]
    
    print(f"Creating animation with {len(frame_dates)} frames...")
    
    # Setup the figure and axis
    fig, ax = plt.subplots(figsize=(12, 6))
    fig.patch.set_facecolor('white')
    
    # Format the date axis
    date_format = DateFormatter('%Y-%m')
    ax.xaxis.set_major_formatter(date_format)
    
    def animate(frame_idx):
        """
        Animation function called for each frame
        Clears and redraws the plot with data up to current date
        """
        ax.clear()
        
        current_date = frame_dates[frame_idx]
        
        # Plot data for each country up to current date
        for country in COUNTRIES:
            # Filter data for this country up to current date
            country_data = filtered_data[
                (filtered_data['Country/Region'] == country) & 
                (filtered_data['Date'] <= current_date)
            ]
            
            if not country_data.empty:
                ax.plot(
                    country_data['Date'],
                    country_data['Cases'],
                    label=country,
                    color=COLORS.get(country, 'gray'),
                    linewidth=2,
                    marker='o' if frame_idx % 10 == 0 else '',
                    markersize=3
                )
        
        # Styling and labels
        ax.legend(loc='upper left', fontsize=12)
        ax.set_title(
            f'COVID-19 Confirmed Cases - {current_date.strftime("%B %d, %Y")}',
            fontsize=16,
            fontweight='bold',
            pad=20
        )
        ax.set_xlabel('Date', fontsize=12)
        ax.set_ylabel('Confirmed Cases', fontsize=12)
        ax.grid(True, alpha=0.3, linestyle='--')
        
        # Format y-axis with commas for readability
        ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{int(x):,}'))
        
        # Rotate date labels for better readability
        plt.xticks(rotation=45, ha='right')
        
        # Set y-axis limit to max value for smooth animation
        max_cases = filtered_data['Cases'].max()
        ax.set_ylim(0, max_cases * 1.05)
        
        # Tight layout to prevent label cutoff
        fig.tight_layout()
    
    # Create the animation
    ani = animation.FuncAnimation(
        fig,
        animate,
        frames=len(frame_dates),
        interval=FRAME_INTERVAL,
        repeat=True
    )
    
    # Save animation
    try:
        print(f"Saving animation to {save_path}...")
        ani.save(save_path, writer='pillow', fps=10)
        print(f"Animation saved successfully!")
    except Exception as e:
        print(f"Could not save animation: {e}")
        print("Showing interactive plot instead...")
    
    # Display the animation
    plt.show()
    
    return ani

def create_static_comparison(filtered_data):
    """
    Creates a static comparison chart as a reference
    """
    fig, ax = plt.subplots(figsize=(12, 6))
    
    for country in COUNTRIES:
        country_data = filtered_data[filtered_data['Country/Region'] == country]
        ax.plot(
            country_data['Date'],
            country_data['Cases'],
            label=country,
            color=COLORS.get(country, 'gray'),
            linewidth=2
        )
    
    ax.legend(loc='upper left', fontsize=12)
    ax.set_title('COVID-19 Confirmed Cases - Complete Timeline', fontsize=16, fontweight='bold')
    ax.set_xlabel('Date', fontsize=12)
    ax.set_ylabel('Confirmed Cases', fontsize=12)
    ax.grid(True, alpha=0.3)
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{int(x):,}'))
    plt.xticks(rotation=45, ha='right')
    fig.tight_layout()
    
    plt.savefig('covid_static_comparison.png', dpi=300, bbox_inches='tight')
    print("Static comparison saved to covid_static_comparison.png")
    plt.show()

if __name__ == '__main__':
    # Check if preprocessed data exists, otherwise download and process
    if os.path.exists('preprocessed_data.csv'):
        print("Loading preprocessed data...")
        filtered_data = pd.read_csv('preprocessed_data.csv')
        filtered_data['Date'] = pd.to_datetime(filtered_data['Date'])
    else:
        print("Preprocessed data not found. Downloading and processing...")
        csv_file = download_dataset()
        if csv_file:
            filtered_data = load_and_preprocess_data(csv_file, countries=COUNTRIES)
        else:
            print("Failed to download dataset")
            exit(1)
    
    # Create static comparison first
    create_static_comparison(filtered_data)
    
    # Create animated visualization
    create_animated_chart(filtered_data)

