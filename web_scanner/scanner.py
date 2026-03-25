import requests
from config import PAYLOADS, TIMEOUT
from utils import log_data

def scan(url):
    results = []

    for payload in PAYLOADS:
        try:
            test_url = f"{url}?q={payload}"
            response = requests.get(test_url, timeout=TIMEOUT)

            if payload in response.text:
                results.append(("XSS", payload))

            if "sql" in response.text.lower():
                results.append(("SQL Injection", payload))

        except Exception as e:
            log_data(f"Error: {e}")

    log_data(f"Scanned {url} -> {results}")
    return results
