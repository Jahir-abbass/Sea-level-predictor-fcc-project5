import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    df = pd.read_csv("epa-sea-level.csv")



    # Create scatter plot
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'])

    # Create first line of best fit
    slope, intercept, *_ = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    years = range(df['Year'].min(), 2051)
    plt.plot(years, intercept + slope * pd.Series(years), 'r')


    # Create second line of best fit
    df_recent = df[df['Year'] >= 2000]
    slope2, intercept2, *_= linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])
    years_recent = range(2000, 2051)
    plt.plot(years_recent, intercept2 + slope2 * pd.Series(years_recent), 'g')


    # Add labels and title
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')

    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()