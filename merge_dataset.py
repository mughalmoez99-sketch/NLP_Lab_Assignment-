import os
import csv

data_folder = "countries_data"
output_file = "global_countries_dataset.csv"

with open(output_file, "w", encoding="utf-8", newline="") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["country", "text"])  # Header
    
    for filename in os.listdir(data_folder):
        if filename.endswith(".txt"):
            country_name = filename.replace(".txt", "").replace("_", " ").title()
            with open(f"{data_folder}/{filename}", "r", encoding="utf-8") as f:
                content = f.read()
            writer.writerow([country_name, content])
            print(f"Merged: {country_name}")

print(f"\nDone! File saved: {output_file}")