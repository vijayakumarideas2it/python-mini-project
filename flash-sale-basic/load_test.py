import requests
import json
from concurrent.futures import ThreadPoolExecutor
from collections import Counter

#URL = "http://127.0.0.1:8000/api/buy/"
URL = "http://127.0.0.1:8000/api/atomic-buy/"
#URL = "http://127.0.0.1:8000/api/reserve-product-in-redis/"
#URL = "http://127.0.0.1:8000/api/fifo-reserve-product-in-redis/"
PAYLOAD = {"product_id": 1}
TOTAL_REQUESTS = 1000
MAX_WORKERS = 100


def buy_product(user_id):
    try:

        payload = {
            "product_id": 1
        }

        response = requests.post(
            URL,
            json=payload,
            timeout=30
        )

        return {
            "user_id": user_id,
            "status": response.status_code,
            "body": response.json(),
        }
    except requests.RequestException as exc:
        return {
            "user_id": user_id,
            "status": "ERROR",
            "body": str(exc),
        }

with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
    results = list(
        executor.map(buy_product, range(1, TOTAL_REQUESTS + 1))
    )

counts = Counter(str(result["status"]) for result in results)
print("Total requests:", len(results))
print("HTTP status counts:", dict(counts))
print("Successful responses:", counts["200"])
print("Rejected responses:", counts["400"])
print("Not found:", counts["404"])
print("Request errors:", counts["ERROR"])

print("\nSample responses:")
for result in results[:]:
    print(json.dumps(result, indent=4))