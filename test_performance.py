"""Measure filtering performance over localhost HTTP."""

import json
from time import perf_counter
from urllib.request import Request, urlopen

URL = "http://127.0.0.1:5002/filter-sort"


def main():
    payload = json.dumps({
        "items": [
            {"id": index, "season": "winter" if index % 2 == 0 else "summer"}
            for index in range(1000)
        ],
        "filter": {"field": "season", "value": "winter"},
    }).encode()
    expected_ids = list(range(0, 1000, 2))

    def run_request():
        request = Request(
            URL, data=payload, headers={"Content-Type": "application/json"},
            method="POST",
        )
        start = perf_counter()
        with urlopen(request, timeout=5) as response:
            body = response.read()
        elapsed_ms = (perf_counter() - start) * 1000
        assert [item["id"] for item in json.loads(body)["items"]] == expected_ids
        return elapsed_ms

    run_request()
    passed = sum(run_request() <= 100 for _ in range(100))
    print(f"{passed}/100 requests completed within 100 ms.")
    assert passed >= 95, "Performance requirement was not met."


if __name__ == "__main__":
    main()
