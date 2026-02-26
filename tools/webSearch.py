from ddgs import DDGS
from datetime import datetime, timedelta

from helpers import callModel

import requests
from readability import Document
from bs4 import BeautifulSoup

import re
from urllib.parse import urlparse

def clean_text(text: str) -> str:
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def is_valid_url(url: str) -> bool:
    blocked_domains = ["youtube.com", "facebook.com", "instagram.com"]
    domain = urlparse(url).netloc
    return not any(b in domain for b in blocked_domains)


def get_full_article(url: str):
    if not is_valid_url(url):
        return None
    headers = {
        "User-Agent": "Mozilla/5.0 (compatible; AI-Copilot/1.0)"
    }
    response = requests.get(url, headers=headers, timeout=10)
    if response.status_code != 200:
        return None
    doc = Document(response.text)
    html = doc.summary()
    soup = BeautifulSoup(html, "html.parser")
    text = soup.get_text(separator="\n")
    text = clean_text(text)
    if len(text) < 300:
        return None
    return {
        "text": text,
        "publish_date": None
    }

def safe_rewrite_query(original_query: str, rewritten: str) -> str:
    rewritten = rewritten.strip()
    # If rewrite too long or empty, fallback
    if len(rewritten) < 3 or len(rewritten) > 150:
        return original_query
    return rewritten


# def rewrite_search_query(query: str) -> str:
#     return f"""
#     Rewrite the following question into a concise web search query optimized for news retrieval.

#     Question:
#     {query}
#     """

def detect_query_type(query: str) -> str:
    q = query.lower()

    if any(w in q for w in ["today", "yesterday", "breaking", "happened", "accident", "news"]):
        return "event"

    if q.startswith("who is") or "biography" in q:
        return "entity"

    return "generic"

def rewrite_search_query(query: str) -> str:
    query_type = detect_query_type(query)

    if query_type == "event":
        return f"Breaking news {query} latest updates"

    if query_type == "entity":
        return f"{query} biography actor details"

    return query

def filter_web_results(results: list) -> str:
    results_text = []
    cutoff = datetime.now() - timedelta(days=30)
    for r in results:
        url = r.get("href")
        if not url:
            continue
        try:
            article = get_full_article(url)
            publish_date = article.get("publish_date")
            if publish_date and publish_date < cutoff:
                continue
            text = article.get("text", "")
            if len(text) < 300:
                continue
            results_text.append(text[:3000])
        except Exception:
            continue
    return "\n---\n".join(results_text)
    

async def web_search(query: str) -> str:
    # search_query_raw = await callModel(rewrite_search_query(query), {"temperature": 0})
    # search_query = safe_rewrite_query(query, search_query_raw)
    search_query = rewrite_search_query(query)
    print("Performing web search for query:", search_query)
    results_text = ""
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(search_query, max_results=5, timelimit="w"))
            results_text = filter_web_results(results)
    except Exception as e:
        print("Web search error:", e)

    print(f"Web search results for '{query}': {results_text}")
    return results_text