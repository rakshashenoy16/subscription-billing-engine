Subscription Billing & Status Evaluation Engine
 Project Overview

This project implements a Subscription Billing & Status Evaluation Engine in Python.

The system processes subscription and usage data for March 2024, applies billing and status business rules, and generates:

billing_output.csv

billing_summary.json

The application is modular, fully unit-tested using unittest, and includes proper logging and error handling to ensure robustness against invalid data.

This project simulates a real-world backend billing system typically used in SaaS or telecom subscription platforms.

I Business Rules Explanation
1. Usage Aggregation

Only usage records from March 2024 are considered.

Usage is aggregated per subscription.

Invalid usage dates are skipped and logged.

If a subscription has no usage records → usage defaults to 0.

2. Billing Rules

For each subscription:

If status = CANCELLED → bill = 0

If status = SUSPENDED → bill = monthly_fee (no overage)

If usage ≤ usage_limit → bill = monthly_fee

If usage > usage_limit:

overage_gb = usage - usage_limit

overage_charge = overage_gb × 10

total_bill = monthly_fee + overage_charge

3. Status Evaluation Rules

If usage > 150% of usage_limit → final_status = SUSPENDED

If previous status was SUSPENDED and usage ≤ usage_limit → final_status = ACTIVE

CANCELLED status never changes

4.  How to Run the Application
Step 1: Navigate to project root
cd userstory8
Step 2: Run the main application
cd src
python main.py
Output Generated:

billing_output.csv

billing_summary.json

logs/billing.log

The application runs end-to-end without manual intervention.

5. How to Run Unit Tests

The project uses Python’s built-in unittest framework.

From the project root directory:

python -m unittest discover -s tests

Expected output:

Ran 10 tests in X.XXXs
OK

All tests must pass successfully.

6. Assumptions Made

Missing usage records imply 0 GB usage.

Invalid numeric fields default safely to 0 where applicable.

Invalid usage dates are skipped and logged.

Billing is calculated per subscription regardless of start/end dates (date filtering is limited to usage month only).

Input CSV files follow the expected schema.

7. Edge Cases Handled

Invalid date formats in usage records.

Missing usage records.

Missing numeric values in usage data.

Cancelled subscriptions (no billing and no status change).

Suspended subscriptions with no overage billing.

Division by zero protection in summary calculation.

Logging prevents crashes due to bad data.