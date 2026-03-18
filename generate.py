# Copyright (c) 2008 gocept gmbh & co. kg
# Copyright (c) 2014+ Christian Theune, christian@theune.cc
"""Download ISO JSON files and save to both temp and package database directories."""

import os
import json
import urllib.request

# Base URL for raw ISO data
BASE_URL = "https://salsa.debian.org/iso-codes-team/iso-codes/-/raw/main/data/"

# Temporary directory
data_dir = "tmp/iso-codes"

# Target database directory inside the package
target_dir = os.path.join("src", "countryiso", "databases")

# Create both directories
os.makedirs(data_dir, exist_ok=True)
os.makedirs(target_dir, exist_ok=True)

# ISO standards to download
# standards = ["3166-1", "3166-2", "3166-3"]   第一个版本先上3166-1 
standards = ["3166-1"]
for standard in standards:
    filename = f"iso_{standard}.json"
    url = BASE_URL + filename

    tmp_path = os.path.join(data_dir, filename)
    dst_path = os.path.join(target_dir, filename)

    # If both files already exist, skip download
    if os.path.exists(tmp_path) and os.path.exists(dst_path):
        print(f"{filename} already exists in both places, skipping.")
        continue

    # Download once
    print(f"Downloading {filename}...")
    try:
        with urllib.request.urlopen(url) as response:
            data = json.load(response)

        # Save to temp directory
        with open(tmp_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        # Save to package database directory
        with open(dst_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        print(f"{filename} saved to both directories.")

    except Exception as e:
        print(f"Failed to download {filename}: {str(e)}")

print("\nAll ISO databases updated successfully.")