
## 🧪 Part 1: Data Loading and Basic Exploration

### ✅ Step 1: Load the Data

```python
import pandas as pd

# Load the metadata.csv file
try:
    df = pd.read_csv('metadata.csv', low_memory=False)
    print("Dataset loaded successfully.")
except FileNotFoundError:
    print("Error: metadata.csv not found.")
except Exception as e:
    print(f"Unexpected error: {e}")
```

### ✅ Step 2: Inspect the First Few Rows

```python
print("\nFirst 5 rows of the dataset:")
print(df.head())
```

### ✅ Step 3: Explore the Structure

```python
# Dimensions
print(f"\nDataset dimensions: {df.shape[0]} rows, {df.shape[1]} columns")

# Data types
print("\nColumn data types:")
print(df.dtypes)

# Missing values
print("\nMissing values per column:")
print(df.isnull().sum().sort_values(ascending=False))

# Basic statistics for numerical columns
print("\nStatistical summary of numerical columns:")
print(df.describe())
```

---

##  Part 2: Data Cleaning and Preparation

### ✅ Step 1: Identify Columns with Many Missing Values

```python
# Threshold: columns with more than 50% missing values
threshold = 0.5 * len(df)
missing_cols = df.columns[df.isnull().sum() > threshold]

print("\nColumns with more than 50% missing values:")
print(missing_cols)
```

### ✅ Step 2: Handle Missing Data

You can either drop or fill missing values depending on the column's importance:

```python
# Drop columns with excessive missing data
df_cleaned = df.drop(columns=missing_cols)

# Fill missing values in key columns (example: 'title', 'abstract')
df_cleaned['title'] = df_cleaned['title'].fillna('No Title')
df_cleaned['abstract'] = df_cleaned['abstract'].fillna('No Abstract')

# Optional: drop rows missing critical identifiers
df_cleaned = df_cleaned.dropna(subset=['cord_uid'])