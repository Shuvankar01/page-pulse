from bs4 import BeautifulSoup, Comment

def parse_html(html: str):
    """
    Parses HTML content to extract SEO and accessibility metrics.
    """
    soup = BeautifulSoup(html, "lxml")

    title = soup.title.get_text(strip=True) if soup.title else ""

    meta_description = ""
    meta = soup.find("meta", attrs={"name": "description"})
    if meta:
        meta_description = meta.get("content", "").strip()

    h1_count = len(soup.find_all("h1"))

    missing_alt = 0
    for img in soup.find_all("img"):
        alt = img.get("alt")
        if not alt or not alt.strip():
            missing_alt += 1

    # Remove non-content tags before counting words
    for tag in soup(["script", "style", "noscript", "svg"]):
        tag.decompose()

    # Remove comments
    comments = soup.find_all(string=lambda text: isinstance(text, Comment))
    for comment in comments:
        comment.extract()

    # Extract text and count words
    text = soup.get_text(separator=" ", strip=True)
    words = text.split()

    return {
        "title": title,
        "meta_description": meta_description,
        "h1_count": h1_count,
        "images_missing_alt": missing_alt,
        "word_count": len(words),
    }