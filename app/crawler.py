import requests
from bs4 import BeautifulSoup
from typing import Dict, Optional

HEADERS = {"User-Agent": "ResearchAgentBot/1.0 (+https://example.org)"}

def fetch_page(url: str, timeout: int = 10) -> Optional[Dict]:
    try:
        r = requests.get(url, headers=HEADERS, timeout=timeout)
        r.raise_for_status()
        soup = BeautifulSoup(r.text, "html.parser")
        title = soup.title.string.strip() if soup.title and soup.title.string else url
        for script in soup(["script", "style"]):
            script.decompose()
        text = " ".join(soup.stripped_strings)
        return {"url": url, "title": title, "content": text}
    except Exception as e:
        print(f"[crawler] failed to fetch {url}: {e}")
        return None
