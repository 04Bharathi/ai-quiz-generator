import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse
import re

def scrape_wikipedia(url: str):
    parsed = urlparse(url)
    if parsed.scheme not in ("http","https") or "wikipedia.org" not in parsed.netloc:
        raise ValueError("Only Wikipedia article URLs are allowed.")
    resp = requests.get(url, timeout=15)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")
    title_tag = soup.find(id="firstHeading")
    title = title_tag.get_text(strip=True) if title_tag else soup.title.string if soup.title else ""
    content_div = soup.find(id="mw-content-text")
    if not content_div:
        content_div = soup.find("div", {"class":"mw-parser-output"})
    if not content_div:
        raise ValueError("Could not find article content on the page.")
    # Keep a copy of raw HTML for reference (bonus)
    raw_html = str(content_div)
    # Remove tables, sup, reference links, and scripts/styles/images
    for tag in content_div.find_all(["sup","table","style","script","img"]):
        tag.decompose()
    sections = []
    sections_text = []
    current_heading = "Intro"
    for child in content_div.children:
        if getattr(child, 'name', None) and child.name and child.name.startswith('h'):
            current_heading = child.get_text(strip=True)
            sections.append(current_heading)
        if getattr(child, 'name', None) == 'p':
            text = child.get_text(" ", strip=True)
            if len(text) > 30 and not re.search(r'Coordinates', text):
                sections_text.append((current_heading, text))
    # Group paragraphs by heading
    grouped = {}
    for h, t in sections_text:
        grouped.setdefault(h, []).append(t)
    full_text = "\n\n".join(["\n".join(v) for k,v in grouped.items()])
    return {"title": title, "clean_text": full_text, "sections": list(grouped.keys()), "sections_text": grouped, "raw_html": raw_html}
