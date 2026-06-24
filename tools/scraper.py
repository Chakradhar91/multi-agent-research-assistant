import requests
from bs4 import BeautifulSoup


def scrape_url(url: str, max_chars: int = 2000) -> str:
    """Scrape readable text content from a URL."""
    try:
        headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/120.0 Safari/537.36"
            )
        }
        response = requests.get(url, headers=headers, timeout=8)
        response.raise_for_status()

        soup = BeautifulSoup(response.content, "html.parser")

        # Remove noise elements
        for tag in soup(["script", "style", "nav", "footer", "header", "iframe", "aside"]):
            tag.decompose()

        # Grab clean text
        lines = [line.strip() for line in soup.get_text(separator="\n").splitlines() if line.strip()]
        text = " ".join(lines)

        return text[:max_chars]

    except Exception as e:
        print(f"[ScraperTool] Could not scrape {url}: {e}")
        return ""