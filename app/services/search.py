import re
import httpx
from bs4 import BeautifulSoup

def _clean(s):
    return re.sub(r"\\s+", " ", s or "").strip()

def search_sources(query, limit=6):
    try:
        from ddgs import DDGS
        with DDGS() as ddgs:
            hits = list(ddgs.text(query, max_results=limit))
    except Exception as e:
        raise RuntimeError(f"Интернет-поиск недоступен: {e}") from e
    found = []
    with httpx.Client(timeout=12, follow_redirects=True,
                      headers={"User-Agent":"Mozilla/5.0 CDZHelper/1.0"}) as client:
        for h in hits:
            url = h.get("href") or h.get("url") or ""
            title = _clean(h.get("title", "")) or url
            text = _clean(h.get("body", ""))
            try:
                page = client.get(url)
                page.raise_for_status()
                soup = BeautifulSoup(page.text, "html.parser")
                for tag in soup(["script","style","nav","footer","header","noscript"]):
                    tag.decompose()
                extracted = _clean((soup.body or soup).get_text(" ", strip=True))
                if extracted:
                    text = extracted[:6500]
            except Exception:
                pass
            if url.startswith("http") and text:
                found.append({"title":title,"url":url,"text":text})
            if len(found) >= limit:
                break
    return found
