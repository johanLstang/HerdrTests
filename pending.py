def count_pending(statuses):
    """Count exact 'Pending' matches in a list of strings."""
    if not isinstance(statuses, list):
        raise TypeError("statuses must be a list")

    count = 0
    for status in statuses:
        if not isinstance(status, str):
            raise TypeError("each status must be a string")
        if status == "Pending":
            count += 1
    return count
