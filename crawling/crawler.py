import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from collections import deque

SKIP_KEYWORDS = ["login", "signup", "register", "cart", "checkout"]

def should_skip(url: str) -> bool:
    return any(keyword in url.lower() for keyword in SKIP_KEYWORDS)

def crawl_website(base_url: str, max_pages: int = 20, max_depth: int = 2):
    visited = set()
    crawled_pages = []
    domain = urlparse(base_url).netloc
    queue = deque([(base_url, 0)])

    while queue and len(crawled_pages) < max_pages:
        current_url, depth = queue.popleft()

        if depth > max_depth or current_url in visited or should_skip(current_url):
            continue

        try:
            response = requests.get(current_url, timeout=10)
            if response.status_code != 200:
                continue
        except requests.RequestException:
            continue

        visited.add(current_url)
        soup = BeautifulSoup(response.text, "html.parser")
        title = soup.title.string.strip() if soup.title else ""

        crawled_pages.append({
            "url": current_url,
            "title": title,
            "html": response.text
        })

        for link in soup.find_all("a", href=True):
            href = link.get("href")
            full_url = urljoin(base_url, href)
            if urlparse(full_url).netloc == domain and full_url not in visited:
                queue.append((full_url, depth + 1))

    return crawled_pages
