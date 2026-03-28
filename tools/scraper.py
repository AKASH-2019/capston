import requests
from bs4 import BeautifulSoup

def web_scraper(url: str) -> str:
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        paragraphs = soup.find_all("p")
        text = " ".join([p.get_text(strip=True) for p in paragraphs])

        return text

    except Exception as e:
        return f"[Scraper Error] {e}"