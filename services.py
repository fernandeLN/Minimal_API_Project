def validate_identity(first_name, name):
    if first_name is None or name is None:
        return False, "Missing 'first_name' or 'name'"

    if not isinstance(first_name, str) or not isinstance(name, str):
        return False, "'first_name' and 'name' must be strings"

    if not first_name.strip() or not name.strip():
        return False, "'first_name' and 'name' cannot be empty"

    return True, None


def build_hello_message(first_name=None, name=None):
    is_valid, error = validate_identity(first_name, name)

    if not is_valid:
        raise ValueError(error)

    return f"Hello {first_name} {name}"
