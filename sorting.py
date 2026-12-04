
def sort_items(items, field, order="asc"):
    if order not in ("asc", "desc"):
        raise ValueError("Order must be asc or desc.")

    available = [
        item for item in items
        if field in item and item[field] is not None
    ]

    missing = [
        item for item in items
        if field not in item or item[field] is None
    ]

    def sort_key(item):
        value = item[field]

        if isinstance(value, (int, float)):
            return (0, value)

        return (1, str(value).casefold())

    result = sorted(
        available,
        key=sort_key,
        reverse=(order == "desc")
    )

    return result + missing
