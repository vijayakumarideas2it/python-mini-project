
import requests
import time
import json
from concurrent.futures import ThreadPoolExecutor, as_completed
from collections import Counter

RESERVE_URL = "http://127.0.0.1:8000/api/fifo-reserve-product-in-redis/"
STATUS_URL = "http://127.0.0.1:8000/api/purchase-result/"

TOTAL_REQUESTS = 1000
MAX_WORKERS = 100
STATUS_POLL_INTERVAL = 1
MAX_STATUS_WAIT = 60

session = requests.Session()


def buy_product(user_id):
    """Submit a purchase request and return its request_id."""
    try:
        response = requests.post(
            RESERVE_URL,
            json={
                "product_id": 1,
                "user_id": user_id,
            },
            timeout=30,
        )

        body = response.json()

        return {
            "user_id": user_id,
            "http_status": response.status_code,
            "request_id": body.get("request_id"),
            "body": body,
        }

    except (requests.RequestException, ValueError) as exc:
        return {
            "user_id": user_id,
            "http_status": "ERROR",
            "request_id": None,
            "body": str(exc),
        }


def get_purchase_status(request_info):
    """Poll the status endpoint until the request reaches a final status."""
    request_id = request_info["request_id"]

    if not request_id:
        return {
            **request_info,
            "final_status": "SUBMISSION_ERROR",
        }

    status_url = f"{STATUS_URL}{request_id}/"
    deadline = time.monotonic() + MAX_STATUS_WAIT

    while time.monotonic() < deadline:
        try:
            response = requests.get(status_url, timeout=10)

            if response.status_code == 404:
                time.sleep(STATUS_POLL_INTERVAL)
                continue

            response.raise_for_status()
            body = response.json()
            current_status = body.get("status", "UNKNOWN")

            # QUEUED and PROCESSING are not final statuses.
            if current_status not in ("QUEUED", "PROCESSING"):
                return {
                    **request_info,
                    "final_status": current_status,
                    "result": body,
                }

        except (requests.RequestException, ValueError) as exc:
            last_error = str(exc)

        time.sleep(STATUS_POLL_INTERVAL)

    return {
        **request_info,
        "final_status": "TIMEOUT",
        "result": {"message": "Final status not received within time limit"},
    }


if __name__ == "__main__":
    # Phase 1: Submit all purchase requests concurrently.
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        submitted = list(
            executor.map(buy_product, range(1, TOTAL_REQUESTS + 1))
        )

    print("Total submitted:", len(submitted))
    print("Requests with IDs:", sum(bool(r["request_id"]) for r in submitted))

    # Phase 2: Poll final results concurrently.
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        futures = [
            executor.submit(get_purchase_status, request_info)
            for request_info in submitted
        ]

        final_results = [
            future.result()
            for future in as_completed(futures)
        ]

    # Summary
    status_counts = Counter(
        str(result["final_status"]) for result in final_results
    )

    print("\nFinal status counts:", dict(status_counts))
    print("Reserved:", status_counts["RESERVED"])
    print("Sold out:", status_counts["SOLD_OUT"])
    print("Errors:", status_counts["ERROR"])
    print("Timed out:", status_counts["TIMEOUT"])

    print("\nResults by user ID:")
    for result in sorted(final_results, key=lambda r: r["user_id"]):
        print(json.dumps({
            "user_id": result["user_id"],
            "request_id": result.get("request_id"),
            "final_status": result["final_status"],
            "result": result.get("result", result.get("body")),
        }, indent=4))
