"""Inject Chinese names from CSV into the ISO 3166-1 JSON database."""

import json
import csv
import os

JSON_PATH = os.path.join("src", "countryiso", "databases", "iso_3166-1.json")
CSV_PATH = "country_codes_zh.csv"  # 你的中文国家CSV


def main():
    # Load CSV: alpha2, alpha3, name(中文)
    alpha2_to_cn = {}
    with open(CSV_PATH, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            alpha2 = row["alpha2"].strip().upper()
            cn_name = row["name"].strip()
            alpha2_to_cn[alpha2] = cn_name

    # Load JSON
    with open(JSON_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    # Add chinese_name field
    for entry in data["3166-1"]:
        alpha2 = entry.get("alpha_2", "").strip().upper()
        entry["chinese_name"] = alpha2_to_cn.get(alpha2, "")

    # Save back to JSON
    with open(JSON_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print("Chinese names injected from CSV successfully.")


if __name__ == "__main__":
    main()