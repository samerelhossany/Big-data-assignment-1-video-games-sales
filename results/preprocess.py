import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.decomposition import PCA
import subprocess

# load raw data
df = pd.read_csv("/app/pipeline/data_raw.csv")
print("Starting preprocessing...")

# ===== DATA CLEANING =====
print("\n--- Data Cleaning ---")

# 1. handle missing values
print(f"Missing values before: {df.isnull().sum().sum()}")
# drop Year column if it has missing values and fill Publisher
df['Year'] = df['Year'].fillna(df['Year'].median())
df['Publisher'] = df['Publisher'].fillna('Unknown')
#df=df.dropna()
print(f"Missing values after: {df.isnull().sum().sum()}")

# 2. remove duplicates
duplicates = df.duplicated().sum()
print(f"Duplicates found: {duplicates}")
#df = df.drop_duplicates()#zero dublicates no need

# ===== FEATURE TRANSFORMATION =====
print("\n--- Feature Transformation ---")

# 1. encode categorical columns
le = LabelEncoder()
#df['Platform_encoded'] = le.fit_transform(df['Platform'])#39 its a bit large
df['Genre_encoded'] = le.fit_transform(df['Genre'])
#df['Publisher_encoded'] = le.fit_transform(df['Publisher'])#31 its a bit large
# Bins are:
# (-inf to 0.5], (0.5 to 2.0], (2.0 to 5.0], (5.0 to +inf)
bin_edges = [-float('inf'), 0.5, 2.0, 5.0, float('inf')]
bin_labels = ['Low', 'Medium', 'High', 'Blockbuster']
# Create the new 'Sales_Category' column
df['Sales_Category'] = pd.cut(df['Global_Sales'], 
                              bins=bin_edges, 
                              labels=bin_labels, 
                              include_lowest=True) # 'include_lowest=True' ensures the minimum value is included

# 2. scale numeric columns
#trust me normalization will ruin everything, I tried log transformation, standard normalization, power transformation and minmax normalization
#scaler = StandardScaler()
#numeric_cols = ['NA_Sales', 'EU_Sales', 'JP_Sales', 'Other_Sales']#'Global_Sales' will be excluded as its a redunduncy
#df[numeric_cols] = scaler.fit_transform(df[numeric_cols])
#print("Categorical encoding and scaling done")

# ===== DIMENSIONALITY REDUCTION =====
print("\n--- Dimensionality Reduction ---")

# 1. select subset of columns
df = df.drop(['Rank', 'Name'], axis=1)
print(f"Columns dropped: Rank, Name")

# 2. apply PCA on sales columns
#pca = PCA(n_components=2)
#sales_pca = pca.fit_transform(df[numeric_cols])
#df['Sales_PC1'] = sales_pca[:, 0]
#df['Sales_PC2'] = sales_pca[:, 1]
#print(f"PCA applied: {pca.explained_variance_ratio_}")

"""
pca = PCA().fit(df[numeric_cols])
cumulative_variance = np.cumsum(pca.explained_variance_ratio_)
threshold = 0.9
n_components = np.argmax(cumulative_variance >= threshold) + 1
print(f"Selected n_components: {n_components}")
print(f"Cumulative variance at this point: {cumulative_variance[n_components-1]:.3f}")
pca_final = PCA(n_components=n_components)
sales_pca = pca_final.fit_transform(df[numeric_cols])
pca_comp_names = [f"Sales_PC{i+1}" for i in range(n_components)]
df[pca_comp_names] = sales_pca
"""
# ===== DISCRETIZATION =====
"""
print("\n--- Discretization ---")

# 1. bin Year into decades
def categorize_year(year):
    if year < 2000:
        return '1980s-1990s'
    elif year < 2010:
        return '2000s'
    else:
        return '2010s'

df['Year_category'] = df['Year'].apply(lambda x: categorize_year(x))

# 2. bin Global_Sales into categories
def categorize_sales(sales):
    if sales < -0.5:
        return 'Low'
    elif sales < 0.5:
        return 'Medium'
    else:
        return 'High'

df['Sales_category'] = df['Global_Sales'].apply(lambda x: categorize_sales(x))
print("Discretization done")
"""
# save preprocessed data
df.to_csv('/app/pipeline/data_preprocessed.csv', index=False)
print("\nPreprocessed data saved as data_preprocessed.csv")

# call next script
subprocess.run(["python3", "analytics.py", "/app/pipeline/data_preprocessed.csv"])
