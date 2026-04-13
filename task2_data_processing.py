"""
Task 2 — Clean the Data & Save as CSV
TrendPulse Project

This script:
1. Loads JSON data from Task 1
2. Cleans duplicates, missing values, and bad data
3. Fixes data types
4. Saves cleaned data as CSV
5. Prints summary statistics
"""

import pandas as pd
import os

# ----------------------------------------
# Step 1 — Find JSON file inside data/
# ----------------------------------------

data_folder = "data"

# Get latest JSON file automatically
json_files = [
    f for f in os.listdir(data_folder)
    if f.endswith(".json")
]

if not json_files:
    print("No JSON file found in data folder.")
    exit()

# Use first JSON file found
json_file_path = os.path.join(
    data_folder,
    json_files[0]
)

# ----------------------------------------
# Load JSON into DataFrame
# ----------------------------------------

df = pd.read_json(json_file_path)

print(
    f"Loaded {len(df)} stories from {json_file_path}"
)

# ----------------------------------------
# Step 2 — Clean the Data
# ----------------------------------------

# Remove duplicate post_id
df = df.drop_duplicates(subset="post_id")

print(
    f"After removing duplicates: {len(df)}"
)

# Remove rows with missing key fields
df = df.dropna(
    subset=["post_id", "title", "score"]
)

print(
    f"After removing nulls: {len(df)}"
)

# Fix data types
df["score"] = df["score"].astype(int)
df["num_comments"] = df["num_comments"].astype(int)

# Remove low quality stories (score < 5)
df = df[df["score"] >= 5]

print(
    f"After removing low scores: {len(df)}"
)

# Remove extra whitespace in titles
df["title"] = df["title"].str.strip()

print(
    f"After stripping whitespace: {len(df)}"
)

# ----------------------------------------
# Step 3 — Save Clean CSV
# ----------------------------------------

csv_file_path = os.path.join(
    data_folder,
    "trends_clean.csv"
)

df.to_csv(
    csv_file_path,
    index=False
)

print(
    f"\nSaved {len(df)} rows to {csv_file_path}"
)

# ----------------------------------------
# Print Summary by Category
# ----------------------------------------

print("\nStories per category:")

category_counts = df["category"].value_counts()

print(category_counts)