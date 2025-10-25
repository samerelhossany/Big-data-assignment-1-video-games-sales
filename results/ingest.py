import sys
import pandas as pd
import subprocess

# get dataset path from command line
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
