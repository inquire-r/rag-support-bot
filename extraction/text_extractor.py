from bs4 import BeautifulSoup
import re

REMOVE_TAGS = ["script", "style", "nav", "footer", "header", "aside", "noscript"]

def extract_clean_text(crawled_pages: list) -> list:
    cleaned_pages = []
    for page in crawled_pages:
        soup = BeautifulSoup(page["html"], "html.parser")
        for tag in REMOVE_TAGS:
            for element in soup.find_all(tag):
                element.decompose()

        text = soup.get_text(separator="\n")
        text = re.sub(r"\n{2,}", "\n", text)
        text = "\n".join(line.strip() for line in text.splitlines() if line.strip())

        cleaned_pages.append({
            "url": page["url"],
            "title": page["title"],
            "text": text
        })
    return cleaned_pages
