import sys
import pandas as pd
import subprocess

#dataset_path = r"C:\Users\samer\Desktop\fall 2025 courses\Big data\assignments\assignment 1\customer-analytics\customer-analytics\results\vgsales.csv"
dataset_path = sys.argv[1]
# load the dataset
df = pd.read_csv(dataset_path)
print("Dataset loaded successfully!")
print(f"Shape: {df.shape}")

# save raw data
df.to_csv("/app/pipeline/data_raw.csv", index=False)
print("Raw data saved as data_raw.csv")

# call next script
subprocess.run(["python3", "preprocess.py", "/app/pipeline/data_raw.csv"])
