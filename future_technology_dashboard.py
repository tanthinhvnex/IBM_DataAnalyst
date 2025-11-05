import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter
import numpy as np
import squarify  # For the treemap
import circlify # For the packed bubble chart

def get_top_10(df, column_name):
    """
    Processes a column of semicolon-separated strings and returns a DataFrame with the top 10 items and their counts.
    """
    data_df = df.dropna(subset=[column_name])
    item_list = []
    for items in data_df[column_name]:
        item_list.extend(items.split(';'))
    item_counts = Counter(item_list)
    top_10_items = item_counts.most_common(10)
    return pd.DataFrame(top_10_items, columns=['item', 'count'])

# Read the CSV file
try:
    df = pd.read_csv('survey_data_updated.csv')

    # Create a 2x2 subplot
    fig, axes = plt.subplots(2, 2, figsize=(20, 15))
    fig.suptitle('Future Technology Trends Dashboard', fontsize=24)

    # --- Panel 1: Top 10 Languages Desired Next Year (Stacked Bar) ---
    top_10_languages = get_top_10(df, 'LanguageWantToWorkWith')
    sns.barplot(ax=axes[0, 0], x='count', y='item', data=top_10_languages, palette='viridis', hue='item', legend=False)
    axes[0, 0].set_title('Top 10 Languages Desired Next Year')
    axes[0, 0].set_xlabel('Number of Developers')
    axes[0, 0].set_ylabel('Language')

    # --- Panel 2: Top 10 Databases Desired Next Year (Stacked Column) ---
    top_10_databases = get_top_10(df, 'DatabaseWantToWorkWith')
    sns.barplot(ax=axes[0, 1], x='item', y='count', data=top_10_databases, palette='plasma', hue='item', legend=False)
    axes[0, 1].set_title('Top 10 Databases Desired Next Year')
    axes[0, 1].set_xlabel('Database')
    axes[0, 1].set_ylabel('Number of Developers')
    axes[0, 1].tick_params(axis='x', rotation=45)

    # --- Panel 3: Top 10 Desired Platforms (Tree Map) ---
    top_10_platforms = get_top_10(df, 'PlatformWantToWorkWith')
    colors = plt.cm.Wistia(np.linspace(0, 1, len(top_10_platforms)))
    squarify.plot(sizes=top_10_platforms['count'], 
                  label=top_10_platforms['item'], 
                  alpha=0.8, 
                  ax=axes[1, 0],
                  color=colors)
    axes[1, 0].set_title('Top 10 Desired Platforms')
    axes[1, 0].axis('off')

    # --- Panel 4: Top 10 Desired Web Frameworks (Packed Bubble Chart) ---
    top_10_frameworks = get_top_10(df, 'WebframeWantToWorkWith')
    
    # Compute circle positions
    circles = circlify.circlify(
        top_10_frameworks['count'].tolist(), 
        show_enclosure=False, 
        target_enclosure=circlify.Circle(x=0, y=0, r=1)
    )

    ax = axes[1, 1]
    ax.set_title('Top 10 Desired Web Frameworks')
    ax.axis('off')

    # Find limits to set them later
    lim = max(
        max(
            abs(circle.x) + circle.r,
            abs(circle.y) + circle.r,
        )
        for circle in circles
    )
    plt.xlim(-lim, lim)
    plt.ylim(-lim, lim)

    # Print circles
    labels = top_10_frameworks['item']
    colors = plt.cm.viridis(np.linspace(0, 1, len(labels)))
    for circle, label, color in zip(circles, labels, colors):
        x, y, r = circle
        ax.add_patch(plt.Circle((x, y), r, alpha=0.7, color=color))
        plt.text(x, y, label, ha='center', va='center', size=10)
    
    # Adjust layout and save the dashboard
    plt.tight_layout(rect=[0, 0.03, 1, 0.95])
    plt.savefig('future_technology_dashboard.png')
    print("Dashboard saved as 'future_technology_dashboard.png'")

except FileNotFoundError:
    print("Error: 'survey_data_updated.csv' not found.")
except ImportError:
    print("Error: The 'squarify' library is required for the treemap. Please install it using 'pip install squarify'.")
except Exception as e:
    print(f"An error occurred: {e}")
