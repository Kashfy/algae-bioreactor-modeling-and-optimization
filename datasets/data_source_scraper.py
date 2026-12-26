
import requests
from bs4 import BeautifulSoup
from pathlib import Path
from urllib.parse import urljoin

url = "https://data.nlr.gov/submissions/76"
folder = Path("ATP3_UFS_Data")
folder.mkdir(exist_ok=True)

# Scrape webpage
response = requests.get(url)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

# Extract downloadable files
files = {}

for link in soup.find_all("a", href=True):
    name = link.get_text(strip=True)

    if name.lower().endswith((".csv", ".pdf", ".txt")):
        files[name] = urljoin(url, link["href"])

# Download files
for name, file_url in files.items():
    path = folder / name

    if path.exists():
        print(f"Skipping: {name}")
        continue

    print(f"Downloading: {name}")

    with requests.get(file_url, stream=True) as response:
        response.raise_for_status()

        with open(path, "wb") as file:
            for chunk in response.iter_content(chunk_size=8192):
                file.write(chunk)

    print(f"Completed: {name}")

print("All downloads completed.")
