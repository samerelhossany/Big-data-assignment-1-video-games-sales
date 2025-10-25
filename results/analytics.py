import pandas as pd
import subprocess

# load preprocessed data
df = pd.read_csv("/app/pipeline/data_preprocessed.csv")

print("Generating insights...")

# Insight 1: Platform distribution
insight1 = f"Total number of games in dataset: {len(df)}\n"
insight1 += f"Number of unique platforms: {df['Platform'].nunique()}\n"
insight1 += f"Most popular platform: {df['Platform'].mode()[0]}\n"
insight1 += f"Platform with most games: {df['Platform'].value_counts().index[0]} ({df['Platform'].value_counts().values[0]} games)\n"

with open("/app/pipeline/insight1.txt", "w") as f:
    f.write(insight1)

# Insight 2: Genre analysis
insight2 = f"Number of unique genres: {df['Genre'].nunique()}\n"
insight2 += f"Most common genre: {df['Genre'].mode()[0]}\n"
insight2 += f"Top 3 genres:\n"
for i, (genre, count) in enumerate(df['Genre'].value_counts().head(3).items(), 1):
    insight2 += f"  {i}. {genre}: {count} games\n"
insight2 += f"Average year of release: {df['Year'].mean():.1f}\n"

with open("/app/pipeline/insight2.txt", "w") as f:
    f.write(insight2)

# Insight 3: Sales statistics
insight3 = f"Sales Statistics (scaled values):\n"
insight3 += f"Mean NA_Sales: {df['NA_Sales'].mean():.4f}\n"
insight3 += f"Mean EU_Sales: {df['EU_Sales'].mean():.4f}\n"
insight3 += f"Mean JP_Sales: {df['JP_Sales'].mean():.4f}\n"
insight3 += f"Standard deviation of Global_Sales: {df['Global_Sales'].std():.4f}\n"
insight3 += f"Year category distribution:\n{df['Year_category'].value_counts().to_string()}\n"

with open("/app/pipeline/insight3.txt", "w") as f:
    f.write(insight3)

print("Insights saved!")

# call next script
subprocess.run(["python3", "visualize.py", "/app/pipeline/data_preprocessed.csv"])
