"""
Task 3 — Analysis with Pandas & NumPy
TrendPulse Project

This script:
1. Loads cleaned CSV data
2. Explores the dataset
3. Performs statistical analysis using NumPy
4. Adds new calculated columns
5. Saves the updated dataset
"""

import pandas as pd
import numpy as np
import os

# ----------------------------------------
# Step 1 — Load Clean CSV
# ----------------------------------------

file_path = os.path.join("data", "trends_clean.csv")

# Load data
df = pd.read_csv(file_path)

print(f"Loaded data: {df.shape}")

# Print first 5 rows
print("\nFirst 5 rows:")
print(df.head())

# ----------------------------------------
# Basic averages using Pandas
# ----------------------------------------

avg_score = df["score"].mean()
avg_comments = df["num_comments"].mean()

print(f"\nAverage score   : {avg_score:.2f}")
print(f"Average comments: {avg_comments:.2f}")


# ----------------------------------------
# Step 2 — NumPy Analysis
# ----------------------------------------

print("\n--- NumPy Stats ---")

# Convert columns to NumPy arrays
scores = df["score"].to_numpy()
comments = df["num_comments"].to_numpy()

# Mean, Median, Std deviation
mean_score = np.mean(scores)
median_score = np.median(scores)
std_score = np.std(scores)

print(f"Mean score   : {mean_score:.2f}")
print(f"Median score : {median_score:.2f}")
print(f"Std deviation: {std_score:.2f}")

# Max and Min
max_score = np.max(scores)
min_score = np.min(scores)

print(f"Max score    : {max_score}")
print(f"Min score    : {min_score}")

# Category with most stories
category_counts = df["category"].value_counts()

top_category = category_counts.idxmax()
top_count = category_counts.max()

print(
    f"\nMost stories in: "
    f"{top_category} ({top_count} stories)"
)

# Story with most comments
max_comments_index = np.argmax(comments)

most_commented_title = df.iloc[
    max_comments_index
]["title"]

most_comments = df.iloc[
    max_comments_index
]["num_comments"]

print(
    f'\nMost commented story: '
    f'"{most_commented_title}" '
    f'— {most_comments} comments'
)


# ----------------------------------------
# Step 3 — Add New Columns
# ----------------------------------------

# Engagement formula
df["engagement"] = (
    df["num_comments"] /
    (df["score"] + 1)
)

# Popularity column
df["is_popular"] = (
    df["score"] > avg_score
)


# ----------------------------------------
# Step 4 — Save New CSV
# ----------------------------------------

output_file = os.path.join(
    "data",
    "trends_analysed.csv"
)

df.to_csv(
    output_file,
    index=False
)

print(
    f"\nSaved to {output_file}"
)