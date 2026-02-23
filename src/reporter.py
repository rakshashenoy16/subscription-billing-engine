import csv
import json

def write_billing_output(filepath, records):
    fieldnames = [
        "subscription_id",
        "customer_id",
        "plan",
        "total_usage_gb",
        "overage_gb",
        "total_bill",
        "final_status"
    ]

    with open(filepath, "w", newline="") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(records)


def write_summary(filepath, records):
    total_subs = len(records)
    active = sum(1 for r in records if r["final_status"] == "ACTIVE")
    suspended = sum(1 for r in records if r["final_status"] == "SUSPENDED")
    cancelled = sum(1 for r in records if r["final_status"] == "CANCELLED")
    total_revenue = sum(float(r["total_bill"]) for r in records)
    average_bill = total_revenue / total_subs if total_subs else 0

    summary = {
        "total_subscriptions": total_subs,
        "active_subscriptions": active,
        "suspended_subscriptions": suspended,
        "cancelled_subscriptions": cancelled,
        "total_revenue": total_revenue,
        "average_bill": average_bill
    }

    with open(filepath, "w") as jsonfile:
        json.dump(summary, jsonfile, indent=4)