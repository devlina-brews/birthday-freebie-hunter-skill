#!/usr/bin/env python3
"""
Lightweight Birthday Offer Page Crawler & Terms Extractor.
Fetches brand loyalty/birthday URLs and extracts key terms (purchase requirements,
lead times, and validity windows) to verify live offers.
"""

import argparse
import json
import re
import urllib.request
from bs4 import BeautifulSoup

KEYWORDS = [
    "birthday", "free", "complimentary", "no purchase", "minimum",
    "shipping", "delivery", "bogo", "buy one get one", "days prior",
    "birthday month", "valid", "redeem"
]

def fetch_and_extract(url: str) -> dict:
    headers = {
        "User-Agent": "Mozilla/5.0 (compatible; BirthdayFreebieHunter/1.0)"
    }
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=12) as resp:
            html = resp.read().decode("utf-8", errors="ignore")
        soup = BeautifulSoup(html, "html.parser")

        for tag in soup(["script", "style", "nav", "footer"]):
            tag.decompose()

        text = " ".join(soup.get_text(separator=" ").split())
        sentences = re.split(r'(?<=[.!?])\s+', text)

        matched = [
            s.strip() for s in sentences
            if any(k in s.lower() for k in KEYWORDS) and 20 < len(s) < 350
        ]

        return {
            "url": url,
            "status": "active",
            "extracted_terms": matched[:12]
        }
    except Exception as e:
        return {
            "url": url,
            "status": "error",
            "error": str(e)
        }

def main():
    parser = argparse.ArgumentParser(description="Verify live brand birthday offer terms.")
    parser.add_argument("--urls", required=True, help="Comma-separated list of brand URLs")
    args = parser.parse_args()

    urls = [u.strip() for u in args.urls.split(",") if u.strip()]
    results = [fetch_and_extract(u) for u in urls]
    print(json.dumps(results, indent=2))

if __name__ == "__main__":
    main()
