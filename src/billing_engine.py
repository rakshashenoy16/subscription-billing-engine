def calculate_bill(monthly_fee, usage, usage_limit, status):
    monthly_fee = float(monthly_fee)
    usage_limit = float(usage_limit)

    if status == "CANCELLED":
        return 0, 0

    if status == "SUSPENDED":
        return 0, monthly_fee

    if usage <= usage_limit:
        return 0, monthly_fee

    overage = usage - usage_limit
    total_bill = monthly_fee + (overage * 10)

    return overage, total_bill