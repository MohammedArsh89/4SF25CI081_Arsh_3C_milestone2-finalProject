from pathlib import Path
from urllib.request import urlretrieve

URL = "https://raw.githubusercontent.com/krishnaik06/playstore-Dataset/main/googleplaystore.csv"
OUTPUT = Path(__file__).resolve().parent / "googleplaystore.csv"

if not OUTPUT.exists():
    print("Downloading Google Play Store CSV...")
    urlretrieve(URL, OUTPUT)
    print(f"Saved: {OUTPUT}")
else:
    print(f"Dataset already exists: {OUTPUT}")
