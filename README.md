# COVID-19 Data Visualization Project

An animated data visualization project that tracks and displays COVID-19 confirmed cases over time across multiple countries using real-world data from Johns Hopkins University CSSE.

## Overview

This project creates interactive and animated visualizations of COVID-19 case progression, making temporal trends intuitive and easy to understand. It demonstrates various computer graphics techniques including frame-based animation, color mapping, and interactive data exploration.

## Features

- **Automated Data Download**: Fetches the latest COVID-19 data from Johns Hopkins CSSE GitHub repository
- **Data Preprocessing**: Transforms wide-format time series data into long format for analysis
- **Matplotlib Animation**: Creates frame-by-frame animated line charts with GIF export
- **Plotly Interactive**: Generates web-based interactive visualizations with zoom, pan, and hover features
- **Multi-Country Comparison**: Compare trends across different countries with color-coded lines
- **Static Exports**: Generate high-quality static images and HTML files for sharing

## Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Setup

1. Clone or download this project

2. Install required dependencies:

```bash
pip install -r requirements.txt
```

The required packages are:
- `pandas` - Data manipulation and analysis
- `matplotlib` - Static and animated plotting
- `plotly` - Interactive web-based visualizations
- `requests` - HTTP library for downloading data

## Usage

### Quick Start

Run the main script for an interactive experience:

```bash
python main.py
```

This will:
1. Download the latest COVID-19 data (if not already downloaded)
2. Preprocess the data
3. Let you choose between Matplotlib or Plotly visualization

### Individual Scripts

#### Data Download and Preprocessing

```bash
python data_loader.py
```

Downloads the dataset and creates `preprocessed_data.csv` for quick access.

#### Matplotlib Animation

```bash
python matplotlib_animation.py
```

Creates:
- An animated GIF showing case progression over time
- A static comparison chart saved as PNG

#### Plotly Interactive Visualization

```bash
python plotly_animation.py
```

Creates:
- An interactive HTML file with animated timeline
- An advanced multi-panel view showing cumulative and daily cases

## Dataset

**Source**: Johns Hopkins University CSSE COVID-19 Time Series Data

**URL**: [GitHub Repository](https://github.com/CSSEGISandData/COVID-19)

**File Used**: `time_series_covid19_confirmed_global.csv`

**Data Structure**:
- Columns: Province/State, Country/Region, Lat, Long, followed by daily cumulative case counts
- Updated regularly with global COVID-19 confirmed cases
- Covers data from January 2020 onwards

## Computer Graphics Techniques Used

### 1. Frame-Based Animation

Both Matplotlib and Plotly implementations use frame-based animation where each frame represents a specific point in time. The animation progressively reveals data points, creating a temporal narrative that shows how the pandemic evolved.

**Technical Implementation**:
- Matplotlib: `animation.FuncAnimation` with custom `animate()` callback
- Plotly: Built-in `animation_frame` parameter with automatic interpolation

### 2. Color Mapping

Each country is assigned a unique, consistent color throughout the visualization to enable quick visual identification and comparison.

**Color Scheme**:
- US: Blue
- India: Orange
- Brazil: Green

This uses categorical color encoding, a fundamental technique in information visualization.

### 3. Dynamic Axis Transformations

**X-Axis (Time)**:
- Automatic date formatting for readability
- Rotated labels to prevent overlap
- Custom formatters (e.g., YYYY-MM format)

**Y-Axis (Cases)**:
- Dynamic scaling to accommodate growing case numbers
- Comma-formatted numbers for thousands/millions
- Fixed range in animations to prevent jarring scale changes

### 4. Interactive Features (Plotly)

**WebGL Rendering**: Hardware-accelerated graphics for smooth interaction with large datasets

**Hover Tooltips**: Real-time data inspection showing exact values and dates

**Zoom and Pan**: User-controlled exploration of specific time periods or case ranges

**Responsive Design**: Automatically adapts to different screen sizes

### 5. Grid Lines and Visual Guides

Semi-transparent grid lines help users estimate values and track trends more accurately across the plot area.

### 6. Line Rendering

Smooth line interpolation between data points using linear or spline interpolation, with configurable line width for emphasis.

## Data Processing Pipeline

### Step 1: Data Acquisition
```python
# Download CSV from Johns Hopkins GitHub
response = requests.get(DATA_URL)
```

### Step 2: Data Transformation
```python
# Convert from wide to long format
data_long = data.melt(
    id_vars=['Province/State', 'Country/Region', 'Lat', 'Long'],
    var_name='Date',
    value_name='Cases'
)
```

### Step 3: Aggregation
```python
# Sum cases across provinces/states for each country
country_data = data_long.groupby(['Country/Region', 'Date'])['Cases'].sum()
```

### Step 4: Filtering
```python
# Select countries of interest
filtered_data = country_data[country_data['Country/Region'].isin(countries)]
```

## Social Usefulness

### 1. Public Health Communication

The animated visualizations make complex epidemiological data accessible to the general public. By showing the progression of cases over time, people can:
- Understand how quickly the virus spread in different regions
- See the impact of public health interventions (lockdowns, vaccinations)
- Recognize patterns and waves of infection

### 2. Policy and Decision Making

Government officials and policymakers can use these visualizations to:
- Compare their country's response effectiveness with others
- Identify critical time periods requiring intervention
- Allocate resources based on trend analysis
- Communicate decisions to the public with data-backed evidence

### 3. Research and Education

Researchers and educators benefit from:
- Quick visual summaries of massive datasets
- Easy comparison across countries and time periods
- Teaching tool for data visualization and pandemic modeling
- Foundation for more advanced statistical analysis

### 4. Media and Journalism

News organizations can use these visualizations to:
- Report on pandemic developments with engaging graphics
- Provide context for daily case numbers
- Tell compelling data-driven stories
- Keep the public informed without overwhelming technical details

### 5. Individual Risk Assessment

Citizens can use these tools to:
- Understand current risk levels in their country
- Make informed decisions about travel and activities
- See how their region compares to others
- Track improvement or deterioration in pandemic conditions

### 6. Transparency and Trust

Open-source visualization of publicly available data:
- Builds public trust through transparency
- Allows independent verification of official reports
- Encourages data-driven decision making
- Demonstrates the importance of open data initiatives

## Customization

### Change Countries

Edit the `COUNTRIES` list in any script:

```python
COUNTRIES = ['US', 'India', 'Brazil', 'Germany', 'France']
```

Or use the interactive prompt in `main.py`.

### Adjust Animation Speed

In `matplotlib_animation.py`:

```python
FRAME_INTERVAL = 100  # milliseconds between frames
SKIP_FRAMES = 5  # show every Nth frame
```

### Change Colors

Update the `COLORS` dictionary:

```python
COLORS = {
    'US': '#1f77b4',
    'India': '#ff7f0e',
    'Brazil': '#2ca02c'
}
```

## Output Files

After running the scripts, you'll find:

- `time_series_covid19_confirmed_global.csv` - Raw data from Johns Hopkins
- `preprocessed_data.csv` - Cleaned and filtered data
- `covid_animation.gif` - Animated chart (Matplotlib)
- `covid_static_comparison.png` - Static comparison chart
- `covid_interactive.html` - Interactive animation (Plotly)
- `covid_advanced_analysis.html` - Multi-panel analysis

## Project Structure

```
├── main.py                      # Main entry point with interactive menu
├── data_loader.py               # Data download and preprocessing
├── matplotlib_animation.py      # Matplotlib-based animation
├── plotly_animation.py          # Plotly-based interactive visualization
├── requirements.txt             # Python dependencies
└── README.md                    # This file
```

## Technical Notes

### Performance Considerations

- Frame skipping in Matplotlib animations reduces file size and improves playback
- Plotly uses WebGL for efficient rendering of large datasets
- Data is cached locally to avoid repeated downloads

### Browser Compatibility

The Plotly HTML outputs work best in modern browsers:
- Chrome/Edge (recommended)
- Firefox
- Safari

### Known Limitations

- GIF export requires sufficient memory for large frame counts
- Very long time series may result in large file sizes
- Some countries have data quality issues (gaps, corrections)

## Troubleshooting

**Problem**: `ModuleNotFoundError`
**Solution**: Install dependencies with `pip install -r requirements.txt`

**Problem**: Animation doesn't show
**Solution**: Make sure you have a display environment. On headless servers, the animation will be saved but not displayed.

**Problem**: Download fails
**Solution**: Check internet connection. The dataset URL may change; verify the current URL on the Johns Hopkins GitHub repository.

**Problem**: Country not found
**Solution**: Run `data_loader.py` to see available country names. Some countries have different naming conventions (e.g., "US" not "USA").

## Future Enhancements

- Add more visualization types (bar charts, maps, heatmaps)
- Include deaths and recovery data
- Per-capita normalization for fairer comparison
- Statistical modeling and prediction
- Real-time data updates
- Web dashboard with multiple views
- Mobile-friendly responsive design

## Credits

**Data Source**: Johns Hopkins University Center for Systems Science and Engineering (CSSE)

**Project Author**: Created as an educational computer graphics project

**Libraries Used**:
- Pandas by Wes McKinney and contributors
- Matplotlib by John D. Hunter and contributors
- Plotly by Plotly Technologies Inc.

## License

This project uses publicly available data and is intended for educational purposes. Please cite Johns Hopkins University CSSE when using this data.

## Acknowledgments

Special thanks to Johns Hopkins University for maintaining and providing this invaluable public dataset throughout the pandemic.

---

**Last Updated**: November 2025

For questions or issues, please refer to the script comments or documentation.

