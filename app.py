
from flask import Flask, jsonify, request

from filtering import filter_items
from sorting import sort_items

app = Flask(__name__)


@app.after_request
def add_cors_headers(response):
    origin = request.headers.get("Origin")
    allowed = ("http://localhost:8000", "http://127.0.0.1:8000")
    if origin in allowed:
        response.headers["Access-Control-Allow-Origin"] = origin
        response.headers["Access-Control-Allow-Methods"] = "POST, OPTIONS"
        response.headers["Access-Control-Allow-Headers"] = "Content-Type"
        response.headers["Vary"] = "Origin"
    return response



@app.post("/filter-sort")
def filter_and_sort():
    body = request.get_json(silent=True)
    if not isinstance(body, dict):
        return jsonify(error="Send a JSON object."), 400

    items = body.get("items")
    if not isinstance(items, list) or any(
        not isinstance(item, dict) for item in items
    ):
        return jsonify(error="items must be an array of objects."), 400

    if "filter" in body:
        criteria = body["filter"]
        if not isinstance(criteria, dict):
            return jsonify(error="filter must be an object."), 400

        field = criteria.get("field")
        if not isinstance(field, str) or not field.strip():
            return jsonify(error="filter.field must be a nonblank string."), 400

        if "value" not in criteria:
            return jsonify(error="filter.value is required."), 400

        items = filter_items(items, field, criteria["value"])

    if "sort" in body:
        criteria = body["sort"]

        if not isinstance(criteria, dict):
            return jsonify(error="sort must be an object."), 400

        field = criteria.get("field")
        order = criteria.get("order", "asc")

        if not isinstance(field, str) or not field.strip():
            return jsonify(error="sort.field must be a nonblank string."), 400

        if order not in ("asc", "desc"):
            return jsonify(error="sort.order must be asc or desc."), 400

        items = sort_items(items, field, order)

    return jsonify(items=items), 200


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5004)
