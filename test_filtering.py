"""Check the running service's filtering responses."""

import json
from urllib.error import HTTPError
from urllib.request import Request, urlopen

URL = "http://127.0.0.1:5004/filter-sort"


def post(payload):
    request = Request(
        URL, data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"}, method="POST",
    )
    try:
        response = urlopen(request, timeout=5)
    except HTTPError as error:
        response = error
    with response:
        return response.status, json.load(response)


if __name__ == "__main__":
    coat = {"title": "Wool coat", "season": "winter"}
    boots = {"title": "Ankle boots", "season": "winter"}
    items = [coat, {"title": "Scarf"}, {"season": "summer"}, boots]

    assert post({"items": items, "filter": {"field": "season", "value": "winter"}}) == (
        200, {"items": [coat, boots]}
    )
    assert post({"items": items, "filter": {"field": "season", "value": "spring"}}) == (
        200, {"items": []}
    )
    assert post({"items": items, "filter": {"field": "season"}})[0] == 400
    print("Filtering checks passed.")
