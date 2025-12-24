import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Import data
df = pd.read_csv("fcc-forum-pageviews.csv", parse_dates=['date'], index_col='date')

# Clean data: remove top 2.5% and bottom 2.5%
lower = df['value'].quantile(0.025)
upper = df['value'].quantile(0.975)
df = df[(df['value'] >= lower) & (df['value'] <= upper)]

def draw_line_plot():
    # Copy of data
    data = df.copy()
    
    fig, ax = plt.subplots(figsize=(15,5))
    ax.plot(data.index, data['value'], color='red')
    ax.set_title("Daily freeCodeCamp Forum Page Views 5/2016-12/2019")
    ax.set_xlabel("Date")
    ax.set_ylabel("Page Views")
    
    fig.savefig("line_plot.png")
    return fig

def draw_bar_plot():
    # Copy of data
    data = df.copy()
    data['year'] = data.index.year
    data['month'] = data.index.month
    
    # Group by year and month and calculate mean
    df_grouped = data.groupby(['year', 'month'])['value'].mean().unstack()
    
    # Plot bar chart
    fig = df_grouped.plot(kind='bar', figsize=(12,6)).figure
    plt.xlabel("Years")
    plt.ylabel("Average Page Views")
    plt.legend(title='Months', labels=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'])
    
    fig.savefig("bar_plot.png")
    return fig

def draw_box_plot():
    # Copy of data
    data = df.copy()
    data.reset_index(inplace=True)
    data['year'] = data['date'].dt.year
    data['month'] = data['date'].dt.strftime('%b')
    data['month_num'] = data['date'].dt.month
    data = data.sort_values('month_num')
    
    fig, axes = plt.subplots(1, 2, figsize=(15,5))
    
    # Year-wise Box Plot (Trend)
    sns.boxplot(x='year', y='value', data=data, ax=axes[0])
    axes[0].set_title("Year-wise Box Plot (Trend)")
    axes[0].set_xlabel("Year")
    axes[0].set_ylabel("Page Views")
    
    # Month-wise Box Plot (Seasonality)
    sns.boxplot(x='month', y='value', data=data, ax=axes[1])
    axes[1].set_title("Month-wise Box Plot (Seasonality)")
    axes[1].set_xlabel("Month")
    axes[1].set_ylabel("Page Views")
    
    fig.savefig("box_plot.png")
    return fig
