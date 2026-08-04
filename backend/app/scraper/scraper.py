"""
File: scraper.py

Purpose:
Extract farmer schemes and prepare RAG documents.
"""

import os
import pandas as pd

from app.config import BASE_URL
from app.scraper.browser import Browser


# Download all schemes
browser = Browser()

schemes = browser.extract_all_schemes(BASE_URL)

print(f"\nTotal Schemes : {len(schemes)}")

# Convert to DataFrame
df = pd.DataFrame(schemes)

# Save CSV
csv_path = "data/processed/farmer_schemes.csv"

df.to_csv(csv_path, index=False, encoding="utf-8")

print(f"CSV saved : {csv_path}")

# Create RAG documents folder
os.makedirs("data/rag", exist_ok=True)

print("\nCreating RAG Documents...\n")

# Create one text file for each scheme
for index, row in df.iterrows():

    scheme_name = row.get("Name of Scheme", f"Scheme_{index + 1}")

    content = ""

    for column in df.columns:

        value = row[column]

        if pd.isna(value):
            continue

        content += f"{column}:\n{value}\n\n"

    file_name = f"data/rag/scheme_{index + 1}.txt"

    with open(file_name, "w", encoding="utf-8") as file:
        file.write(content)

    print(f"Created : {file_name}")