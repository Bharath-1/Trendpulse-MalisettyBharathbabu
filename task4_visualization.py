"""
Task 4 — Visualizations
TrendPulse Project

This script:
1. Loads analysed CSV data
2. Creates 3 charts using Matplotlib
3. Saves each chart as PNG
4. Combines all charts into a dashboard
"""

import pandas as pd
import matplotlib.pyplot as plt
import os

# ----------------------------------------
# Step 1 — Load Data
# ----------------------------------------

file_path = os.path.join(
    "data",
    "trends_analysed.csv"
)

df = pd.read_csv(file_path)

print("Data loaded successfully.")

# ----------------------------------------
# Create outputs folder if needed
# ----------------------------------------

output_folder = "outputs"

if not os.path.exists(output_folder):
    os.makedirs(output_folder)

print("Outputs folder ready.")


# ----------------------------------------
# Helper Function — Shorten Titles
# ----------------------------------------

def shorten_title(title, max_length=50):
    """
    Shortens long titles to max_length characters
    Adds ... if shortened
    """
    if len(title) > max_length:
        return title[:max_length] + "..."
    return title


# ----------------------------------------
# Chart 1 — Top 10 Stories by Score
# ----------------------------------------

# Get top 10 stories
top10 = df.sort_values(
    by="score",
    ascending=False
).head(10)

# Shorten titles
titles = [
    shorten_title(t)
    for t in top10["title"]
]

scores = top10["score"]

plt.figure()

plt.barh(titles, scores)

plt.title("Top 10 Stories by Score")
plt.xlabel("Score")
plt.ylabel("Story Title")

plt.gca().invert_yaxis()

chart1_path = os.path.join(
    output_folder,
    "chart1_top_stories.png"
)

plt.tight_layout()

plt.savefig(chart1_path)

plt.close()

print("Chart 1 saved.")


# ----------------------------------------
# Chart 2 — Stories per Category
# ----------------------------------------

category_counts = df["category"].value_counts()

categories = category_counts.index
counts = category_counts.values

colors = [
    "blue",
    "green",
    "red",
    "purple",
    "orange"
]

plt.figure()

plt.bar(
    categories,
    counts,
    color=colors[:len(categories)]
)

plt.title("Stories per Category")
plt.xlabel("Category")
plt.ylabel("Number of Stories")

chart2_path = os.path.join(
    output_folder,
    "chart2_categories.png"
)

plt.tight_layout()

plt.savefig(chart2_path)

plt.close()

print("Chart 2 saved.")


# ----------------------------------------
# Chart 3 — Scatter Plot
# ----------------------------------------

popular = df[df["is_popular"] == True]
not_popular = df[df["is_popular"] == False]

plt.figure()

plt.scatter(
    popular["score"],
    popular["num_comments"],
    label="Popular",
    alpha=0.7
)

plt.scatter(
    not_popular["score"],
    not_popular["num_comments"],
    label="Not Popular",
    alpha=0.7
)

plt.title("Score vs Comments")
plt.xlabel("Score")
plt.ylabel("Number of Comments")

plt.legend()

chart3_path = os.path.join(
    output_folder,
    "chart3_scatter.png"
)

plt.tight_layout()

plt.savefig(chart3_path)

plt.close()

print("Chart 3 saved.")


# ----------------------------------------
# Bonus — Dashboard
# ----------------------------------------

fig, axes = plt.subplots(1, 3, figsize=(18, 5))

# Chart 1 in dashboard
axes[0].barh(titles, scores)
axes[0].set_title("Top 10 Stories")
axes[0].set_xlabel("Score")
axes[0].invert_yaxis()

# Chart 2 in dashboard
axes[1].bar(
    categories,
    counts,
    color=colors[:len(categories)]
)
axes[1].set_title("Stories per Category")
axes[1].set_xlabel("Category")

# Chart 3 in dashboard
axes[2].scatter(
    popular["score"],
    popular["num_comments"],
    label="Popular",
    alpha=0.7
)

axes[2].scatter(
    not_popular["score"],
    not_popular["num_comments"],
    label="Not Popular",
    alpha=0.7
)

axes[2].set_title("Score vs Comments")
axes[2].set_xlabel("Score")
axes[2].set_ylabel("Comments")

axes[2].legend()

# Overall dashboard title
fig.suptitle(
    "TrendPulse Dashboard",
    fontsize=16
)

dashboard_path = os.path.join(
    output_folder,
    "dashboard.png"
)

plt.tight_layout()

plt.savefig(dashboard_path)

plt.close()

print("Dashboard saved.")

print("\nAll charts created successfully.")