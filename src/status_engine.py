def evaluate_status(current_status, usage, usage_limit):
    usage_limit = float(usage_limit)

    if current_status == "CANCELLED":
        return "CANCELLED"

    if usage > 1.5 * usage_limit:
        return "SUSPENDED"

    if current_status == "SUSPENDED" and usage <= usage_limit:
        return "ACTIVE"

    return current_status