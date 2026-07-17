from pathlib import Path
import requests

# Folder where downloaded articles will be stored
DATA_DIR = Path("data/raw/wikipedia")
DATA_DIR.mkdir(parents=True, exist_ok=True)


def fetch_article(title: str):
    """
    Download a Wikipedia article using the REST API.
    Returns the article text if successful, otherwise None.
    """

    url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{title.replace(' ', '_')}"

    try:

        headers = {
            "User-Agent": "HistoricalEventAnalyst/1.0 (Educational Project)"
        }

        response = requests.get(
            url,
            headers=headers,
            timeout=10
        )
        response.raise_for_status()

        data = response.json()

        return data.get("extract")

    except requests.RequestException as e:
        print(f"Error downloading '{title}': {e}")
        return None

# save the article to a text file    
def save_article(title: str, text: str):
    """
    Save an article as a text file.
    """

    filename = title.replace(" ", "_") + ".txt"

    file_path = DATA_DIR / filename

    with open(file_path, "w", encoding="utf-8") as file:
        file.write(text)

    print(f"Saved: {file_path}")

#connect the two functions to download and save an article
def download_article(title: str):
    """
    Download and save one Wikipedia article.
    """

    print(f"Downloading: {title}")

    article = fetch_article(title)

    if article:
        save_article(title, article)
    else:
        print(f"Failed to download: {title}")

if __name__ == "__main__":

    download_article("World War I")