# Quick Start Guide

Get up and running with COVID-19 visualizations in 3 simple steps.

## Step 1: Install Dependencies

Open your terminal and run:

```bash
pip install -r requirements.txt
```

This installs pandas, matplotlib, plotly, and requests.

## Step 2: Run the Program

```bash
python main.py
```

The program will:
- Download the latest COVID-19 data automatically
- Process it for visualization
- Give you a menu to choose your visualization type

## Step 3: Choose Your Visualization

When prompted, select:

- **Option 1**: Matplotlib Animation - Creates animated GIF
- **Option 2**: Plotly Interactive - Creates interactive HTML
- **Option 3**: Both - Runs both visualization types

## What You'll Get

### Matplotlib Output:
- `covid_animation.gif` - Animated visualization
- `covid_static_comparison.png` - Static comparison chart

### Plotly Output:
- `covid_interactive.html` - Open in browser for interactive animation
- `covid_advanced_analysis.html` - Multi-panel analysis dashboard

## Customization

Want to visualize different countries?

When running `main.py`, choose 'y' when asked about custom countries, then enter:

```
US, India, Brazil, Germany, France
```

Or any other countries from the dataset.

## Tips

- First run takes longer (downloads ~5MB data file)
- Subsequent runs are faster (uses cached data)
- Delete `preprocessed_data.csv` to force fresh download
- Open HTML files in Chrome/Firefox for best experience

## Need Help?

See the full README.md for detailed documentation, troubleshooting, and technical details.

## Example Output

The animations will show:
- Lines growing over time for each country
- Different colors for easy comparison
- Date labels showing progression
- Case counts with proper formatting

Enjoy exploring the data!

