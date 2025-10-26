
import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt
import seaborn as sns
sns.set(style="whitegrid")

#file_path = "Downloads/Financial Sample.xlsx" 
file_path=input('Enter your file path :')
file_ext = os.path.splitext(file_path)[1].lower()

try:
    if file_ext == ".csv":
        df = pd.read_csv(file_path)
    elif file_ext in [".xls", ".xlsx"]:
        if file_ext == ".xlsx":
            df = pd.read_excel(file_path, engine='openpyxl')
        else:
            df = pd.read_excel(file_path, engine='xlrd')  # only needed for old .xls files
    else:
        raise ValueError("Unsupported file type! Use CSV or Excel file.")
    print(f"Dataset loaded successfully! ({file_path})\n")
except FileNotFoundError:
    print(" File not found! Please check the path.")
    exit()

print("First 5 rows of dataset:")
print(df.head(10)) #gives the top 10 rows(info) default is 5 

# (CLEANING) Drop completely empty rows
df.dropna(how='all', inplace=True)  #removing NaN values from rows and columns

# Identify date columns and convert to datetime
date_cols = [col for col in df.columns if 'date' in col.lower()]  #[new_item for item in iterable if condition]
for col in date_cols:
    df[col] = pd.to_datetime(df[col], errors='coerce')

# Identify numeric columns and fill NaNs with 0
num_cols = df.select_dtypes(include=np.number).columns  #it returns only column names which contains interger values
df[num_cols] = df[num_cols].fillna(0)

# Identify categorical columns
cat_cols = df.select_dtypes(include='object').columns

print("\n Data Cleaning Done!")
print("Columns after cleaning:", df.columns.tolist())


print("\n Basic Statistics for numeric columns:")
for col in num_cols:
    print(f"{col}: Mean={df[col].mean():,.2f}, Median={df[col].median():,.2f}, Std={df[col].std():,.2f}")

# TOP CATEGORIES
# -----------------------------
if len(cat_cols) > 0:
    group_col = cat_cols[0]  # first categorical column
    print(f"\n Top 10 Categories by frequency in '{group_col}':")
    top_categories = df[group_col].value_counts().head(10)
    print(top_categories)

    # Optional: bar plot for top categories
    plt.figure(figsize=(10,5))
    sns.barplot(x=top_categories.index, y=top_categories.values, palette="viridis")
    plt.title(f"Top 10 {group_col}")
    plt.ylabel("Count")
    plt.xticks(rotation=45)
    plt.show()
else:
    print("\nNo categorical column found for top categories.")

# -----------------------------
# STEP 5: GROUP-WISE SUM / MAX ANALYSIS
# -----------------------------
if len(cat_cols) > 0 and len(num_cols) > 0:
    group_stats = df.groupby(group_col)[num_cols].sum().sort_values(by=num_cols[0], ascending=False)
    print(f"\n Group-wise sum stats by '{group_col}' (top 10):")
    print(group_stats.head(10))
else:
    print("\nNo categorical + numeric combination for group-wise analysis.")

# -----------------------------
# STEP 6: TREND / TIME ANALYSIS
# -----------------------------
if len(date_cols) > 0 and len(num_cols) > 0:
    date_col = date_cols[0]
    trend = df.groupby(date_col)[num_cols].sum().reset_index()
    print(f"\n📆 Trend Analysis by '{date_col}' (first 10 rows):")
    print(trend.head(10))

    # Optional: line plot for first numeric column
    plt.figure(figsize=(12,5))
    sns.lineplot(data=trend, x=date_col, y=num_cols[0])
    plt.title(f"Trend of {num_cols[0]} over {date_col}")
    plt.xlabel(date_col)
    plt.ylabel(num_cols[0])
    plt.xticks(rotation=45)
    plt.show()
else:
    print("\nNo date + numeric columns for trend analysis.")

# -----------------------------
# STEP 7: NUMPY INSIGHTS
# -----------------------------
print("\n NumPy Insights:")
for col in num_cols:
    arr = np.array(df[col])
    print(f"{col}: Max={np.max(arr):,.0f}, Min={np.min(arr):,.0f}, Std={np.std(arr):,.0f}")

print("\n Universal Data Analysis Complete!")
