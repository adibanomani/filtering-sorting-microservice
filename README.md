# Filtering and Sorting

## Communication Contract

### Microservice

The Filtering and Sorting microservice accepts a list of JSON objects. The filtering operation returns the objects whose selected field equals the requested value, in their original order.

### How to Request Data

Send an HTTP POST request to `http://127.0.0.1:5002/filter-sort` with `Content-Type: application/json`.

- `items` is an array of objects.
- `filter.field` is the nonblank name of the field to check.
- `filter.value` is the JSON value to match. Items missing the field are skipped.

~~~json
{
  "items": [
    {"title": "Wool coat", "season": "winter"},
    {"title": "Linen shirt", "season": "summer"}
  ],
  "filter": {"field": "season", "value": "winter"}
}
~~~

~~~bash
curl -i http://127.0.0.1:5002/filter-sort \
  -H 'Content-Type: application/json' \
  -d '{"items":[{"title":"Wool coat","season":"winter"},{"title":"Linen shirt","season":"summer"}],"filter":{"field":"season","value":"winter"}}'
~~~

### How to Receive Data

A successful request returns HTTP 200 and a JSON object containing `items`.

~~~json
{"items": [{"title": "Wool coat", "season": "winter"}]}
~~~

A filter with zero matches returns `{"items":[]}`. A request with only `items` returns that list. Invalid input returns HTTP 400 with an `error` message. 
### Performance Requirement

After one localhost warm-up request, at least 95 of 100 filtering requests with 1,000 items each must complete within 100 ms each, measured by the client.

### Test Results

The localhost filtering benchmark completed 100 of 100 timed requests within 100 ms. Each response contained the expected items. Manual HTTP checks returned one winter item for the winter query and an empty list for the spring query.

With the service running, execute the checked-in tests from a second Terminal tab.

~~~bash
python3 test_filtering.py
python3 test_performance.py
~~~

## UML Sequence Diagram

~~~mermaid
sequenceDiagram
    participant Client as Main Program
    participant API as Filtering and Sorting process
    Client->>API: POST /filter-sort with items, field, and value
    API->>API: Validate JSON and filter items
    API-->>Client: HTTP 200 with matching items
~~~

## Setup

Run these commands in the repository folder.

~~~bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
~~~

Flask listens on `127.0.0.1:5002`. Keep that process running while sending requests from another terminal or the Main Program.


## Sorting

The sorting operation organizes items by a selected field
in ascending or descending order.

### How to Request Sorting

Send an HTTP POST request to:
http://127.0.0.1:5002/filter-sort

- sort.field: The field to sort by.
- sort.order: asc or desc. The default is asc.

Example request:

```json
{
  "items": [
    {"title": "Wool coat", "price": 80},
    {"title": "Linen shirt", "price": 25},
    {"title": "Jeans", "price": 50}
  ],
  "sort": {
    "field": "price",
    "order": "asc"
  }
}
```

### Example Response

```json
{
  "items": [
    {"title": "Linen shirt", "price": 25},
    {"title": "Jeans", "price": 50},
    {"title": "Wool coat", "price": 80}
  ]
}
```

The microservice supports numerical and alphabetical sorting.
Alphabetical sorting is case-insensitive. Missing or null
values are placed at the end.

Filtering and sorting can also be used together.
Filtering is performed first, followed by sorting.

### Sorting Tests

Run the following command while the service is running:

python test_sorting.py

### Test Results

- Ascending sorting: Passed
- Descending sorting: Passed
- Alphabetical sorting: Passed
- Combined filtering and sorting: Passed
- Invalid input handling: Passed
- Existing filtering tests: Passed
- Filtering performance: 100/100 requests within 100 ms
