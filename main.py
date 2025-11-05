import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter

def plot_top_10(df, column_name, title, x_label, y_label, filename):
    """
    Processes a column of semicolon-separated strings, counts the occurrences of each item,
    and plots the top 10.
    """
    # Drop rows where the column is NaN
    data_df = df.dropna(subset=[column_name])
    
    # Create a list to hold all individual items
    item_list = []
    
    # Split the strings and add each item to the list
    for items in data_df[column_name]:
        item_list.extend(items.split(';'))
        
    # Count the occurrences of each item
    item_counts = Counter(item_list)
    
    # Get the top 10 most common items
    top_10_items = item_counts.most_common(10)
    
    # Create a DataFrame for plotting
    top_10_df = pd.DataFrame(top_10_items, columns=[y_label, 'Count'])
    
    print(f"Top 10 {title}:")
    print(top_10_df)
    
    # --- Data Visualization ---
    
    plt.figure(figsize=(10, 6))
    sns.barplot(x='Count', y=y_label, data=top_10_df, hue=y_label, palette='viridis', legend=False)
    plt.title(title, fontsize=16)
    plt.xlabel(x_label, fontsize=12)
    plt.ylabel(y_label, fontsize=12)
    plt.tight_layout()
    
    # Save the plot to a file
    plt.savefig(filename)
    print(f"\nChart saved as '{filename}'")
    
    # Display the plot
    plt.show()

# Read the CSV file into a pandas DataFrame
try:
    df = pd.read_csv('survey_data_updated.csv')

    # --- Data Processing and Visualization for all specified columns ---
    plot_top_10(df, 'LanguageHaveWorkedWith', 'Top 10 Most Popular Programming Languages', 'Number of Developers', 'Language', 'top_10_languages.png')
    plot_top_10(df, 'LanguageWantToWorkWith', 'Top 10 Most Desired Programming Languages', 'Number of Developers', 'Language', 'top_10_desired_languages.png')
    plot_top_10(df, 'DatabaseHaveWorkedWith', 'Top 10 Most Popular Databases', 'Number of Developers', 'Database', 'top_10_databases.png')
    plot_top_10(df, 'DatabaseWantToWorkWith', 'Top 10 Most Desired Databases', 'Number of Developers', 'Database', 'top_10_desired_databases.png')
    plot_top_10(df, 'PlatformHaveWorkedWith', 'Top 10 Most Popular Platforms', 'Number of Developers', 'Platform', 'top_10_platforms.png')
    plot_top_10(df, 'PlatformWantToWorkWith', 'Top 10 Most Desired Platforms', 'Number of Developers', 'Platform', 'top_10_desired_platforms.png')

except FileNotFoundError:
    print("Error: 'survey_data_updated.csv' not found. Make sure the file is in the same directory as the script.")
except Exception as e:
    print(f"An error occurred: {e}")
