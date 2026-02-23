from datetime import datetime
import logging

TARGET_YEAR = 2024
TARGET_MONTH = 3

def aggregate_usage(usage_records):
    usage_map = {}

    for record in usage_records:
        try:
            date = datetime.strptime(record["usage_date"], "%Y-%m-%d")

            if date.year == TARGET_YEAR and date.month == TARGET_MONTH:
                sub_id = record["subscription_id"]
                data_used = float(record.get("data_used_gb", 0) or 0)
                usage_map[sub_id] = usage_map.get(sub_id, 0) + data_used

        except Exception:
            logging.warning(
        f"Invalid usage record skipped | subscription_id={record.get('subscription_id')} | record={record}"
    )
            

    return usage_map