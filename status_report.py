def status_report(statuses):
    """Count exact matches for known statuses without modifying the list."""
    if not isinstance(statuses, list):
        raise TypeError("statuses must be a list")

    counts = {"Pending": 0, "InProgress": 0, "Done": 0}
    for status in statuses:
        if not isinstance(status, str):
            raise TypeError("each status must be a string")
        if status in counts:
            counts[status] += 1
    return counts
