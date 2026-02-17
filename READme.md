# Project Overview
This project is a Python-based analytics system that processes customer and order data to generate business insights.
The system:
- Loads customer and order datasets
- Filters valid May 2024 delivered orders
- Calculates customer purchase metrics
- Classifies customers into loyalty segments
- Determines customer activity status
- Generates CSV and JSON reports
- Includes unit tests with 80%+ coverage

# Business Objectives
1) Identify high-value customers (Platinum, Gold, Silver, Bronze)
2) Measure total revenue and customer spending
3) Detect inactive or low-engagement customers
4) Support marketing campaigns with data-driven segmentation
5) Ensure accurate and reliable reporting

# Assumptions & Test Cases Handled
Assumptions
1) Only May 2024 DELIVERED orders are counted
2) Negative amounts are ignored
3) Invalid dates are skipped
4) Customers with no orders still appear in output

Test Cases Covered
- Aggregation Tests
1) test_customer_order_aggregation
2) test_invalid_order_date_ignored
3) test_negative_order_amount_ignored

- Loyalty Tests
1) test_platinum_customer_classification
2) test_gold_customer_classification
3) test_silver_customer_classification
4) test_bronze_customer_classification

- Activity Status Tests
1) test_active_customer_with_orders
2) test_active_customer_without_orders
3) test_inactive_customer_status

# Execution steps

In terminal run:---
python src/main.py

# Test execution steps

First set python path for tests:----
$env:PYTHONPATH="src"

Then type which files to execute:---
python -m unittest tests.filename