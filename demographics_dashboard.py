import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import geopandas as gpd
import requests
import zipfile
import os
import textwrap

# Read the CSV file
try:
    df = pd.read_csv('survey_data_updated.csv')

    # Create a 2x2 subplot
    fig, axes = plt.subplots(2, 2, figsize=(20, 15), gridspec_kw={'width_ratios': [1, 1.5]})
    fig.suptitle('Demographics Dashboard', fontsize=24)

    # --- Panel 1: Respondents by Age (Pie Chart) ---
    # --- Panel 1: Respondents by Age (Pie Chart) ---
    age_counts = df['Age'].value_counts()
    patches, texts = axes[0, 0].pie(age_counts, startangle=140, colors=sns.color_palette('viridis', len(age_counts)))
    axes[0, 0].set_title('Respondents by Age')
    
    # Create legend labels with percentages
    total = sum(age_counts)
    legend_labels = [f'{label}: {value/total*100:1.1f}%' for label, value in age_counts.items()]
    
    # Add the legend to the new axes
    axes[0, 0].legend(patches, legend_labels, title="Age", loc="best")
    axes[0, 0].axis('equal')  # Equal aspect ratio ensures that pie is drawn as a circle.

    # --- Panel 2: Respondent Count by Country (Map Chart) ---
    country_counts = df['Country'].value_counts().reset_index()
    country_counts.columns = ['country', 'count']
    
    # Download and load world map shapefile if not present
    shapefile_path = 'ne_110m_admin_0_countries/ne_110m_admin_0_countries.shp'
    if not os.path.exists(shapefile_path):
        print("Downloading shapefile...")
        url = 'https://naciscdn.org/naturalearth/110m/cultural/ne_110m_admin_0_countries.zip'
        r = requests.get(url)
        with open('ne_110m_admin_0_countries.zip', 'wb') as f:
            f.write(r.content)
        
        with zipfile.ZipFile('ne_110m_admin_0_countries.zip', 'r') as zip_ref:
            zip_ref.extractall('ne_110m_admin_0_countries')
        print("Shapefile downloaded and extracted.")

    world = gpd.read_file(shapefile_path)
    
    # Merge data
    world = world.merge(country_counts, how='left', left_on='ADMIN', right_on='country')
    world['count'] = world['count'].fillna(0)
    
    # Plot map
    world.plot(column='count', ax=axes[0, 1], legend=True,
               legend_kwds={'label': "Number of Respondents", 'orientation': "horizontal"},
               cmap='viridis', missing_kwds={'color': 'lightgrey'})
    axes[0, 1].set_title('Respondent Count by Country')
    axes[0, 1].set_axis_off()

    # --- Panel 3: Respondent Distribution by Education Level (Bar Chart) ---
    ed_level_counts = df['EdLevel'].value_counts()
    sns.barplot(ax=axes[1, 0], x=ed_level_counts.values, y=ed_level_counts.index, palette='plasma', hue=ed_level_counts.index, legend=False)
    axes[1, 0].set_title('Respondent Distribution by Education Level')
    axes[1, 0].set_xlabel('Number of Respondents')
    axes[1, 0].set_ylabel('Education Level')
    # Wrap y-axis labels
    wrapped_labels = [textwrap.fill(label, 20) for label in ed_level_counts.index]
    axes[1, 0].set_yticks(range(len(wrapped_labels)))
    axes[1, 0].set_yticklabels(wrapped_labels)

    # --- Panel 4: Respondent Count by Age, Classified by Education Level (Stacked Bar Chart) ---
    age_ed_df = df.groupby(['Age', 'EdLevel']).size().unstack(fill_value=0)
    age_ed_df.plot(kind='bar', stacked=True, ax=axes[1, 1], colormap='cividis')
    axes[1, 1].set_title('Respondent Count by Age, Classified by Education Level')
    axes[1, 1].set_xlabel('Age Group')
    axes[1, 1].set_ylabel('Number of Respondents')
    axes[1, 1].tick_params(axis='x', rotation=45)
    axes[1, 1].legend(title='Education Level')

    # Adjust layout and save the dashboard
    plt.tight_layout(rect=[0, 0.03, 1, 0.95])
    plt.savefig('demographics_dashboard.png')
    print("Dashboard saved as 'demographics_dashboard.png'")

except FileNotFoundError:
    print("Error: 'survey_data_updated.csv' not found.")
except Exception as e:
    print(f"An error occurred: {e}")
