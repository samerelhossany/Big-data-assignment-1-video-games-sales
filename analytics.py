import pandas as pd
import subprocess

# load preprocessed data
df = pd.read_csv("/app/pipeline/data_preprocessed.csv")

print("Generating insights...")
"""
# Insight 1: Platform distribution
insight1 = f"Total number of games in dataset: {len(df)}\n"
insight1 += f"Number of unique platforms: {df['Platform'].nunique()}\n"
insight1 += f"Most popular platform: {df['Platform'].mode()[0]}\n"
insight1 += f"Platform with most games: {df['Platform'].value_counts().index[0]} ({df['Platform'].value_counts().values[0]} games)\n"
"""
#Insight 1: top 3 publishers of all the time
top_publishers = df.groupby('Publisher')['Global_Sales'].sum().sort_values(ascending=False).head(3)
insight1 = "Top 3 Publishers by Total Global Sales:\n"
for i, (publisher, sales) in enumerate(top_publishers.items(), 1):
    insight1 += f"  {i}. {publisher}: {sales:.2f} million\n"

with open("/app/pipeline/insight1.txt", "w") as f:
    f.write(insight1)

# Insight 2: Genre analysis
"""
insight2 = f"Number of unique genres: {df['Genre'].nunique()}\n"
insight2 += f"Most common genre: {df['Genre'].mode()[0]}\n"
insight2 += f"Top 3 genres:\n"
for i, (genre, count) in enumerate(df['Genre'].value_counts().head(3).items(), 1):
    insight2 += f"  {i}. {genre}: {count} games\n"
"""
top_genres = df.groupby('Genre')['Global_Sales'].sum().sort_values(ascending=False).head(3)
insight2 = "Top 3 Genres by Total Global Sales:\n"
for i, (genre, sales) in enumerate(top_genres.items(), 1):
    insight2 += f"  {i}. {genre}: {sales:.2f} million\n"

with open("/app/pipeline/insight2.txt", "w") as f:
    f.write(insight2)

# Insight 3: Sales statistics
"""
insight3 = f"Sales Statistics (scaled values):\n"
insight3 += f"Mean NA_Sales: {df['NA_Sales'].mean():.4f}\n"
insight3 += f"Mean EU_Sales: {df['EU_Sales'].mean():.4f}\n"
insight3 += f"Mean JP_Sales: {df['JP_Sales'].mean():.4f}\n"
insight3 += f"Standard deviation of Global_Sales: {df['Global_Sales'].std():.4f}\n"
insight3 += f"Year category distribution:\n{df['Year_category'].value_counts().to_string()}\n"
"""
na_top_genre = df.groupby('Genre')['NA_Sales'].sum().idxmax()
jp_top_genre = df.groupby('Genre')['JP_Sales'].sum().idxmax()
EU_top_genre = df.groupby('Genre')['EU_Sales'].sum().idxmax()
insight3 = "Regional Market Differences:\n"
insight3 += f"  - The top genre in North America is: {na_top_genre}\n"
insight3 += f"  - The top genre in Japan is: {jp_top_genre}\n"
insight3 += f"  - The top genre in Europe is: {EU_top_genre}\n"
with open("/app/pipeline/insight3.txt", "w") as f:
    f.write(insight3)


category_dist = df['Sales_Category'].value_counts(normalize=True) * 100

insight4 = "Product Catalog Distribution by Sales Category:\n"
insight3 += f"  - Blockbuster (>5M): {category_dist.get('Blockbuster', 0):.2f}%\n"
insight4 += f"  - High (2M-5M):     {category_dist.get('High', 0):.2f}%\n"
insight4 += f"  - Medium (0.5M-2M): {category_dist.get('Medium', 0):.2f}%\n"
insight4 += f"  - Low (<=0.5M):     {category_dist.get('Low', 0):.2f}%\n"

# This insight tells a manager that, for example, 83% of their
# entire catalog consists of 'Low' sellers. That is a powerful insight.

with open("insight4.txt", "w") as f:
    f.write(insight4)

print("Insights saved!")

# call next script
subprocess.run(["python3", "visualize.py", "/app/pipeline/data_preprocessed.csv"])
