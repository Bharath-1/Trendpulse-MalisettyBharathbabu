"""
Task 1 — Fetch Data from HackerNews API
TrendPulse Project

This script:
1. Fetches top story IDs from HackerNews
2. Fetches story details
3. Categorizes stories based on keywords
4. Collects up to 25 stories per category
5. Saves results to a JSON file in data/ folder
"""

import requests
import time
import json
import os
from datetime import datetime

# ----------------------------------------
# API URLs
# ----------------------------------------

TOP_STORIES_URL = "https://hacker-news.firebaseio.com/v0/topstories.json"
ITEM_URL = "https://hacker-news.firebaseio.com/v0/item/{}.json"

# Required header
headers = {"User-Agent": "TrendPulse/1.0"}


# ----------------------------------------
# Category Keywords
# ----------------------------------------

categories = {
    "technology": [
        "ai", "software", "tech", "code",
        "computer", "data", "cloud",
        "api", "gpu", "llm"
    ],

    "worldnews": [
        "war", "government", "country",
        "president", "election",
        "climate", "attack", "global"
    ],

    "sports": [
        "nfl", "nba", "fifa",
        "sport", "game",
        "team", "player",
        "league", "championship"
    ],

    "science": [
        "research", "study",
        "space", "physics",
        "biology", "discovery",
        "nasa", "genome"
    ],

    "entertainment": [
        "movie", "film", "music",
        "netflix", "game",
        "book", "show",
        "award", "streaming"
    ]
}


# ----------------------------------------
# Function: Assign Category
# ----------------------------------------

def assign_category(title):
    """
    Checks if title contains keywords
    Returns matching category or None
    """

    if not title:
        return None

    title_lower = title.lower()

    for category, keywords in categories.items():
        for keyword in keywords:
            if keyword in title_lower:
                return category

    return None


# ----------------------------------------
# Step 1 — Fetch Top Story IDs
# ----------------------------------------

try:
    response = requests.get(TOP_STORIES_URL, headers=headers)

    if response.status_code != 200:
        print("Failed to fetch top stories.")
        exit()

    top_story_ids = response.json()

except Exception as e:
    print("Error fetching top stories:", e)
    exit()


# Take only first 500 IDs
top_story_ids = top_story_ids[:500]


# ----------------------------------------
# Prepare Storage
# ----------------------------------------

collected_stories = []

# Track number of stories per category
category_counts = {
    category: 0
    for category in categories
}


# ----------------------------------------
# Step 2 — Fetch Story Details
# ----------------------------------------

for story_id in top_story_ids:

    try:
        story_url = ITEM_URL.format(story_id)

        response = requests.get(
            story_url,
            headers=headers
        )

        if response.status_code != 200:
            print(f"Failed to fetch story {story_id}")
            continue

        story = response.json()

    except Exception as e:
        print(f"Error fetching story {story_id}: {e}")
        continue

    # Extract title
    title = story.get("title")

    # Assign category
    category = assign_category(title)

    # Skip if no category match
    if not category:
        continue

    # Check category limit (25)
    if category_counts[category] >= 25:
        continue

    # ----------------------------------------
    # Extract Required Fields
    # ----------------------------------------

    story_data = {
        "post_id": story.get("id"),
        "title": title,
        "category": category,
        "score": story.get("score"),
        "num_comments": story.get("descendants", 0),
        "author": story.get("by"),
        "collected_at": datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )
    }

    collected_stories.append(story_data)

    category_counts[category] += 1

    # ----------------------------------------
    # Sleep AFTER category reaches limit
    # ----------------------------------------

    if category_counts[category] == 25:
        time.sleep(2)

    # Stop if all categories filled
    if all(count >= 25 for count in category_counts.values()):
        break


# ----------------------------------------
# Step 3 — Save to JSON File
# ----------------------------------------

# Create data folder if not exists
if not os.path.exists("data"):
    os.makedirs("data")


# Create filename with today's date
date_str = datetime.now().strftime("%Y%m%d")

filename = f"data/trends_{date_str}.json"


# Save JSON
with open(filename, "w", encoding="utf-8") as f:
    json.dump(
        collected_stories,
        f,
        indent=4
    )


# ----------------------------------------
# Final Output
# ----------------------------------------

print(
    f"Collected {len(collected_stories)} stories. "
    f"Saved to {filename}"
)