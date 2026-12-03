def filter_items(items, field, value):
    """Return items whose specified field equals the requested value."""
    return [
        item
        for item in items
        if field in item and item[field] == value
    ]
