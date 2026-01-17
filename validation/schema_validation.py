def validate_api_data(data):
    if not isinstance(data, dict):
        raise ValueError("Invalid API response format")

    if "entries" not in data:
        raise ValueError("Missing 'entries' field")

    return True
