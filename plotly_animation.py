"""
COVID-19 Interactive Animated Visualization using Plotly
Creates an interactive web-based animated chart with zoom, pan, and hover features
"""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os
from data_loader import download_dataset, load_and_preprocess_data

# Configuration
COUNTRIES = ['US', 'India', 'Brazil']

def create_plotly_animation(filtered_data, output_html='covid_interactive.html'):
    """
    Creates an interactive animated line chart using Plotly Express
    
    Computer Graphics Techniques Used:
    - Interactive rendering: WebGL-based rendering for smooth interaction
    - Animation frames: Time-based frame interpolation
    - Dynamic tooltips: Hover information shows precise values
    - Color encoding: Categorical color mapping for countries
    - Responsive design: Automatically adapts to screen size
    """
    
    print("Creating interactive Plotly animation...")
    
    # Create the animated line chart
    fig = px.line(
        filtered_data,
        x='Date',
        y='Cases',
        color='Country/Region',
        title='COVID-19 Confirmed Cases Over Time - Interactive Animation',
        labels={
            'Cases': 'Confirmed Cases',
            'Date': 'Date',
            'Country/Region': 'Country'
        },
        animation_frame='Date',
        range_y=[0, filtered_data['Cases'].max() * 1.05],
        line_shape='linear'
    )
    
    # Update layout for better appearance
    fig.update_layout(
        title={
            'text': 'COVID-19 Confirmed Cases - Interactive Timeline',
            'x': 0.5,
            'xanchor': 'center',
            'font': {'size': 20, 'family': 'Arial, sans-serif'}
        },
        xaxis_title='Date',
        yaxis_title='Confirmed Cases',
        hovermode='closest',
        legend=dict(
            title='Country',
            orientation='v',
            yanchor='top',
            y=0.99,
            xanchor='left',
            x=0.01,
            bgcolor='rgba(255, 255, 255, 0.8)'
        ),
        plot_bgcolor='rgba(240, 240, 240, 0.5)',
        font=dict(size=12)
    )
    
    # Add grid lines for better readability
    fig.update_xaxes(showgrid=True, gridwidth=1, gridcolor='rgba(128, 128, 128, 0.2)')
    fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor='rgba(128, 128, 128, 0.2)')
    
    # Update line appearance
    fig.update_traces(line=dict(width=3))
    
    # Save as HTML for sharing
    fig.write_html(output_html)
    print(f"Interactive visualization saved to {output_html}")
    print("Open this file in a web browser to view the animation")
    
    # Display in browser
    fig.show()
    
    return fig

def create_advanced_plotly_chart(filtered_data):
    """
    Creates an advanced multi-panel interactive visualization
    Shows both cumulative and daily new cases
    """
    
    print("Creating advanced multi-panel visualization...")
    
    # Calculate daily new cases
    filtered_data_sorted = filtered_data.sort_values(['Country/Region', 'Date'])
    filtered_data_sorted['Daily_New'] = filtered_data_sorted.groupby('Country/Region')['Cases'].diff()
    filtered_data_sorted['Daily_New'] = filtered_data_sorted['Daily_New'].fillna(0)
    
    # Create subplots
    from plotly.subplots import make_subplots
    
    fig = make_subplots(
        rows=2, cols=1,
        subplot_titles=('Cumulative Confirmed Cases', 'Daily New Cases (7-day avg)'),
        vertical_spacing=0.15,
        row_heights=[0.5, 0.5]
    )
    
    colors = {'US': 'blue', 'India': 'orange', 'Brazil': 'green'}
    
    for country in COUNTRIES:
        country_data = filtered_data_sorted[filtered_data_sorted['Country/Region'] == country]
        
        # Add cumulative cases trace
        fig.add_trace(
            go.Scatter(
                x=country_data['Date'],
                y=country_data['Cases'],
                mode='lines',
                name=country,
                line=dict(color=colors.get(country, 'gray'), width=2),
                legendgroup=country,
                hovertemplate='<b>%{fullData.name}</b><br>Date: %{x}<br>Cases: %{y:,}<extra></extra>'
            ),
            row=1, col=1
        )
        
        # Calculate 7-day rolling average for daily cases
        country_data['Daily_7day_avg'] = country_data['Daily_New'].rolling(window=7, min_periods=1).mean()
        
        # Add daily new cases trace
        fig.add_trace(
            go.Scatter(
                x=country_data['Date'],
                y=country_data['Daily_7day_avg'],
                mode='lines',
                name=country,
                line=dict(color=colors.get(country, 'gray'), width=2),
                legendgroup=country,
                showlegend=False,
                hovertemplate='<b>%{fullData.name}</b><br>Date: %{x}<br>Daily New (7-day avg): %{y:,.0f}<extra></extra>'
            ),
            row=2, col=1
        )
    
    # Update layout
    fig.update_layout(
        title_text='COVID-19 Cases Analysis - Multi-Panel View',
        title_x=0.5,
        title_font_size=20,
        hovermode='x unified',
        height=800,
        showlegend=True,
        legend=dict(
            orientation='v',
            yanchor='top',
            y=0.99,
            xanchor='right',
            x=0.99
        )
    )
    
    # Update axes
    fig.update_xaxes(title_text='Date', row=2, col=1)
    fig.update_yaxes(title_text='Cumulative Cases', row=1, col=1)
    fig.update_yaxes(title_text='Daily New Cases', row=2, col=1)
    
    # Save and show
    fig.write_html('covid_advanced_analysis.html')
    print("Advanced visualization saved to covid_advanced_analysis.html")
    fig.show()
    
    return fig

if __name__ == '__main__':
    # Load data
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
    
    # Create simple animated chart
    create_plotly_animation(filtered_data)
    
    # Create advanced multi-panel chart
    create_advanced_plotly_chart(filtered_data)

