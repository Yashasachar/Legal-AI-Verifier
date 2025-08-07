# verifier.py

import re
import requests

def extract_citations(text):
    pattern = r"[A-Z][a-zA-Z]+ v\. [A-Z][a-zA-Z]+, \d+ [A-Z][a-zA-Z\.]+ \d+ \(\d{4}\)"
    return re.findall(pattern, text)

def verify_case_citation(citation):
    query = citation.split(',')[0]  # Use "Smith v. Jones"
    url = f"https://www.courtlistener.com/api/rest/v3/search/?q={query}&type=o"
    try:
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return data["count"] > 0
        else:
            return False
    except:
        return False

def process_legal_text(text):
    results = []
    citations = extract_citations(text)
    for cite in citations:
        exists = verify_case_citation(cite)
        results.append((cite, exists))
    return results
