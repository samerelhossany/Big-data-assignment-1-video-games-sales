# Video Game Sales Analysis Pipeline

## Project Overview
This project analyzes video game sales data using a dockerized Python pipeline. The pipeline includes data ingestion, preprocessing, analytics, visualization, and clustering.


## Team Members
Samer Elhossany           221001697
Alzahraa saeed Gwyly      221000968
Mohamed Magdy             221001891


## Project Structure
```
customer-analytics/
├── Dockerfile              # Docker configuration
├── ingest.py              # Load raw dataset
├── preprocess.py          # Data cleaning and transformation
├── analytics.py           # Generate text insights
├── visualize.py           # Create visualizations
├── cluster.py             # K-Means clustering
├── summary.sh             # Copy results and cleanup
├── README.md              # This file
└── results/               # Output folder (created after execution)
```

## Requirements
- Docker installed on your system
- Video game sales dataset (vgsales.csv)

## Execution Flow

### 1. Build Docker Image
```bash
docker build -t video-game-pipeline .
```

### 2. Run Docker Container
Replace `<path-to-dataset>` with your actual dataset path:

**Windows:**
```powershell
docker run -it --name video-game-container -v "C:\Users\samer\Desktop\fall 2025 courses\Big data\assignments\assignment 1\customer-analytics\customer-analytics\results\vgsales.csv":/app/pipeline/vgsales.csv video-game-pipeline
```

**Linux/Mac:**
```bash
docker run -it --name video-game-container -v /path/to/vgsales.csv:/app/pipeline/vgsales.csv video-game-pipeline
```

### 3. Start Pipeline Inside Container
Once inside the container, run:
```bash
python3 ingest.py /app/pipeline/vgsales.csv
```

The pipeline will automatically execute all scripts in sequence:
1. `ingest.py` - Loads data and saves as `data_raw.csv`
2. `preprocess.py` - Cleans and transforms data
3. `analytics.py` - Generates 3 insight files
4. `visualize.py` - Creates correlation heatmap
5. `cluster.py` - Performs K-Means clustering

### 4. Copy Results to Host
Open a **new terminal** on your host machine (not in container) and run:

**Windows (PowerShell):**
```powershell
cd "your path"
bash summary.sh
```

**Linux/Mac:**
```bash
cd /path/to/customer-analytics
bash summary.sh
```

This will:
- Copy all outputs to `customer-analytics/results/`
- Stop and remove the container

## Pipeline Details

### Data Preprocessing (preprocess.py)
**Data Cleaning:**
- Fill missing Year values with median
- Fill missing Publisher values with 'Unknown'
- Remove duplicate records


**Feature Engineering:**
- Encoded `Genre` into numerical values
- **Binned `Global_Sales` into a new `Sales_Category` column ('Low', 'Medium', 'High', 'Blockbuster')**



### Analytics (analytics.py)
Generates 3 text files with insights:
- **insight1.txt**: Top 3 Publishers by Total Global Sales
- **insight2.txt**: Top 3 Genres by Total Global Sales
- **insight3.txt**: Top Genre in each region
- **insight4.txt**: Product Catalog Distribution (percentage of games in each sales category)

### Visualization (visualize.py)
Creates `summary_plot.png` showing correlation heatmap of sales data

### Clustering (cluster.py)
Uses 5 validation methods to determine optimal k:
1. Elbow Method
2. Silhouette Score
3. Calinski-Harabasz Index
4. Davies-Bouldin Index
5. Gap Statistic

Selects the median k value (consensus) and performs final clustering.

## Output Files
After execution, `results/` folder contains:
- `data_raw.csv` - Original dataset
- `data_preprocessed.csv` - Cleaned and transformed data
- `insight1.txt` - Platform insights
- `insight2.txt` - Genre insights
- `insight3.txt` - Sales statistics
- `summary_plot.png` - Correlation heatmap
- `clusters.txt` - Clustering results


### insight1.txt
```
Top 3 Publishers by Total Global Sales:
  1. Nintendo: 1786.56 million
  2. Electronic Arts: 1110.32 million
  3. Activision: 727.46 million

```

### insight2.txt
```
Top 3 Genres by Total Global Sales:
  1. Action: 1751.18 million
  2. Sports: 1330.93 million
  3. Shooter: 1037.37 million
```
### insight3.txt
```
Regional Market Differences:
  - The top genre in North America is: Action
  - The top genre in Japan is: Role-Playing
  - The top genre in Europe is: Action
```

### insight4.txt
```
Product Catalog Distribution by Sales Category:
  - High (2M-5M):     3.86%
  - Medium (0.5M-2M): 18.68%
  - Low (<=0.5M):     76.22%
```

### clusters.txt
```
K-Means Clustering Results
==========================

Number of clusters: 7
Total samples clustered: 16598

Validation Methods Results:
  - Elbow Method: k = 10
  - Silhouette Score: k = 2
  - Calinski-Harabasz: k = 2
  - Davies-Bouldin: k = 7
  - Gap Statistic: k = 10

Consensus k value: 7

Cluster Distribution:
Cluster 0    14751
Cluster 1       27
Cluster 2     1419
Cluster 3      233
Cluster 4        1
Cluster 5      165
Cluster 6        2
```


### Container already exists
```bash
docker rm video-game-container
```

### Permission denied on summary.sh
```bash
chmod +x summary.sh
```



