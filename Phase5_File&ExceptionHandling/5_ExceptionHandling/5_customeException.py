class InvalidAPIKeyError(Exception):
    pass

def validate_api_key(api_key):

    if not api_key:
        raise InvalidAPIKeyError("API key is missing")

    return True

# validate_api_key("")