
import requests

URL = "http://127.0.0.1:5002/filter-sort"

items = [
    {"title": "Wool coat", "price": 80, "season": "winter"},
    {"title": "Linen shirt", "price": 25, "season": "summer"},
    {"title": "Jeans", "price": 50, "season": "winter"}
]

# Test ascending sorting
response = requests.post(URL, json={
    "items": items,
    "sort": {"field": "price", "order": "asc"}
})

assert response.status_code == 200
assert [i["price"] for i in response.json()["items"]] == [25, 50, 80]
print("Ascending sorting passed")

# Test descending sorting
response = requests.post(URL, json={
    "items": items,
    "sort": {"field": "price", "order": "desc"}
})

assert response.status_code == 200
assert [i["price"] for i in response.json()["items"]] == [80, 50, 25]
print("Descending sorting passed")

# Test alphabetical sorting
response = requests.post(URL, json={
    "items": items,
    "sort": {"field": "title", "order": "asc"}
})

assert response.status_code == 200
assert [i["title"] for i in response.json()["items"]] == [
    "Jeans", "Linen shirt", "Wool coat"
]
print("Alphabetical sorting passed")

# Test filtering and sorting together
response = requests.post(URL, json={
    "items": items,
    "filter": {"field": "season", "value": "winter"},
    "sort": {"field": "price", "order": "asc"}
})

assert response.status_code == 200
assert [i["price"] for i in response.json()["items"]] == [50, 80]
print("Combined filtering and sorting passed")

# Test invalid sorting order
response = requests.post(URL, json={
    "items": items,
    "sort": {"field": "price", "order": "invalid"}
})

assert response.status_code == 400
print("Invalid input test passed")

print("All sorting tests passed!")
