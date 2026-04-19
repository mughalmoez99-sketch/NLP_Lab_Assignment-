import importlib
import csv
import os
import re
import subprocess
import sys
import time

def ensure_package(module_name, package_name=None):
    try:
        return importlib.import_module(module_name)
    except ModuleNotFoundError:
        package = package_name or module_name
        print(f"[INFO] Installing missing package: {package}")
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        return importlib.import_module(module_name)

requests = ensure_package("requests")
BeautifulSoup = ensure_package("bs4").BeautifulSoup

# =====================================================
# SIRF 10 MUSLIM COUNTRIES
# =====================================================
MUSLIM_COUNTRIES = [
    "Pakistan",
    "Indonesia",
    "Egypt",
    "Turkey",
    "Saudi Arabia",
    "Bangladesh",
    "Iran",
    "Malaysia",
    "Nigeria",
    "Morocco"
]

# =====================================================
# HEART DISEASE TOPICS
# =====================================================
HEART_TOPICS = [
    "cardiovascular disease",
    "heart disease",
    "coronary artery disease",
    "hypertension",
    "heart failure"
]

def scrape_heart_disease_by_country():
    os.makedirs("countries_data", exist_ok=True)
    headers = {'User-Agent': 'Mozilla/5.0'}
    data = []

    print(f"[INFO] Total countries: {len(MUSLIM_COUNTRIES)}")
    print(f"[INFO] Starting scraping...\n")

    for country in MUSLIM_COUNTRIES:
        combined_text = ""

        for topic in HEART_TOPICS:
            search_title = f"{topic} in {country}"
            page_url = f"https://en.wikipedia.org/wiki/{search_title.replace(' ', '_')}"

            try:
                res = requests.get(page_url, headers=headers, timeout=10)

                if res.status_code != 200:
                    page_url = f"https://en.wikipedia.org/wiki/{topic.replace(' ', '_')}"
                    res = requests.get(page_url, headers=headers, timeout=10)

                if res.status_code == 200:
                    page = BeautifulSoup(res.text, "html.parser")
                    paragraphs = page.find_all("p")
                    for p in paragraphs:
                        content = p.get_text().strip()
                        if country.lower() in content.lower() or topic.lower() in content.lower():
                            combined_text += content + "\n"

            except Exception:
                pass

            time.sleep(0.5)

        if len(combined_text) > 300:
            combined_text = re.sub(r"\[\d+\]", "", combined_text)
            safe_name = country.lower().replace(' ', '_')
            filename = f"countries_data/{safe_name}_heart_disease.txt"

            with open(filename, "w", encoding="utf-8") as f:
                f.write(f"Country: {country}\n")
                f.write(f"Topic: Heart Disease Data\n")
                f.write("=" * 50 + "\n\n")
                f.write(combined_text)

            data.append([country, combined_text[:5000]])
            print(f"[✔] Saved: {country}")
        else:
            print(f"[~] Limited data: {country}")

    # =====================================================
    # CSV FILE BANAO
    # =====================================================
    with open("muslim_countries_heart_disease.csv", "w", newline="", encoding="utf-8") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(["Country", "Heart_Disease_Text"])
        writer.writerows(data)

    print("\n" + "=" * 50)
    print("✅ DONE!")
    print(f"✅ Files saved in: countries_data/")
    print(f"✅ Master CSV: muslim_countries_heart_disease.csv")
    print(f"✅ Total saved: {len(data)} / {len(MUSLIM_COUNTRIES)}")
    print("=" * 50)

if __name__ == "__main__":
    scrape_heart_disease_by_country()