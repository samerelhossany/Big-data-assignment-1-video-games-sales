import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import subprocess

# load preprocessed data
df = pd.read_csv("/app/pipeline/data_preprocessed.csv")

print("Creating visualization...")

# create correlation heatmap
plt.figure(figsize=(10, 8))
numeric_cols = ['NA_Sales', 'EU_Sales', 'JP_Sales', 'Other_Sales', 'Global_Sales', 'Year']
correlation = df[numeric_cols].corr()
sns.heatmap(correlation, annot=True, cmap='coolwarm', center=0)
plt.title("Correlation Heatmap of Video Game Sales")
plt.tight_layout()
plt.savefig("/app/pipeline/summary_plot.png")
print("Visualization saved as summary_plot.png")

# call next script
subprocess.run(["python3", "cluster.py", "/app/pipeline/data_preprocessed.csv"])
