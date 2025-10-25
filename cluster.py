import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score, calinski_harabasz_score, davies_bouldin_score
import matplotlib.pyplot as plt
from sklearn.preprocessing import  StandardScaler

# load preprocessed data
df = pd.read_csv("/app/pipeline/data_preprocessed.csv")

print("Starting K-Means clustering...")

# select features for clustering
#cluster_features = ['Platform_encoded', 'Genre_encoded', 'NA_Sales', 'EU_Sales', 'JP_Sales']
features = ['NA_Sales', 'EU_Sales', 'JP_Sales', 'Other_Sales']
df_cluster = df[features]
print("Scaling features...")
scaler = StandardScaler()
features_scaled = scaler.fit_transform(df_cluster)

print(f"Clustering on {len(df_cluster)} samples")

# ===== METHOD 1: ELBOW METHOD =====
print("\n--- Method 1: Elbow Method ---")
inertias = []
K_range = range(2, 11)
for k in K_range:
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    kmeans.fit(features_scaled)
    inertias.append(kmeans.inertia_)

# find elbow (simple approach)
diffs = np.diff(inertias)
elbow_k = K_range[np.argmax(diffs) + 1] if len(diffs) > 0 else 3
print(f"Elbow method suggests k = {elbow_k}")

# ===== METHOD 2: SILHOUETTE SCORE =====
print("\n--- Method 2: Silhouette Score ---")
silhouette_scores = []
for k in K_range:
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    labels = kmeans.fit_predict(features_scaled)
    score = silhouette_score(features_scaled, labels)
    silhouette_scores.append(score)

silhouette_k = K_range[np.argmax(silhouette_scores)]
print(f"Silhouette score suggests k = {silhouette_k}")

# ===== METHOD 3: CALINSKI-HARABASZ INDEX =====
print("\n--- Method 3: Calinski-Harabasz Index ---")
ch_scores = []
for k in K_range:
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    labels = kmeans.fit_predict(features_scaled)
    score = calinski_harabasz_score(features_scaled, labels)
    ch_scores.append(score)

ch_k = K_range[np.argmax(ch_scores)]
print(f"Calinski-Harabasz index suggests k = {ch_k}")

# ===== METHOD 4: DAVIES-BOULDIN INDEX =====
print("\n--- Method 4: Davies-Bouldin Index ---")
db_scores = []
for k in K_range:
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    labels = kmeans.fit_predict(features_scaled)
    score = davies_bouldin_score(features_scaled, labels)
    db_scores.append(score)

db_k = K_range[np.argmin(db_scores)]
print(f"Davies-Bouldin index suggests k = {db_k}")

# ===== METHOD 5: GAP STATISTIC (simplified) =====
print("\n--- Method 5: Gap Statistic ---")
# simplified gap statistic implementation
gaps = []
for k in K_range:
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    kmeans.fit(features_scaled)
    
    # actual within-cluster dispersion
    W_k = kmeans.inertia_
    
    # reference within-cluster dispersion (random uniform data)
    random_data = np.random.uniform(features_scaled.min().min(), features_scaled.max().max(), 
                                    size=features_scaled.shape)
    kmeans_ref = KMeans(n_clusters=k, random_state=42, n_init=10)
    kmeans_ref.fit(random_data)
    W_k_ref = kmeans_ref.inertia_
    
    gap = np.log(W_k_ref) - np.log(W_k)
    gaps.append(gap)

gap_k = K_range[np.argmax(gaps)]
print(f"Gap statistic suggests k = {gap_k}")

# ===== CONSENSUS =====
print("\n--- Finding Consensus ---")
all_k_values = [elbow_k, silhouette_k, ch_k, db_k, gap_k]
print(f"All suggested k values: {all_k_values}")

# find most common k
from collections import Counter
#k_counts = Counter(all_k_values)
#max_freq = max(k_counts.values())
all_k_values.sort()
# Filter elements with the maximum frequency and get the minimum value
#final_k = min(key for key, freq in k_counts.items() if freq == max_freq)
final_k=all_k_values[2]

#final_k = k_counts.most_common(1)[0][0]
print(f"\nMost common k value (consensus): {final_k}")

# ===== FINAL CLUSTERING =====
print(f"\n--- Running final K-Means with k={final_k} ---")
final_kmeans = KMeans(n_clusters=final_k, random_state=42, n_init=10)
# This is how you do it:
df['Cluster'] = final_kmeans.fit_predict(features_scaled)

cluster_counts = df['Cluster'].value_counts().sort_index()

# save results
with open("/app/pipeline/clusters.txt", "w") as f:
    f.write(f"K-Means Clustering Results\n")
    f.write(f"==========================\n\n")
    f.write(f"Number of clusters: {final_k}\n")
    f.write(f"Total samples clustered: {len(df_cluster)}\n\n")
    f.write(f"Validation Methods Results:\n")
    f.write(f"  - Elbow Method: k = {elbow_k}\n")
    f.write(f"  - Silhouette Score: k = {silhouette_k}\n")
    f.write(f"  - Calinski-Harabasz: k = {ch_k}\n")
    f.write(f"  - Davies-Bouldin: k = {db_k}\n")
    f.write(f"  - Gap Statistic: k = {gap_k}\n")
    f.write(f"\nConsensus k value: {final_k}\n\n")
    f.write(f"Cluster Distribution:\n")
    for cluster, count in cluster_counts.items():
        f.write(f"  Cluster {cluster}: {count} samples\n")

print("Clustering complete! Results saved to clusters.txt")
