# How many business days (Monday through Friday) are there between 2024-02-24 and 2024-09-02?
# The dates are in the year-month-day format. Include both the start and end date in your count if they fall on business days. Exclude weekends (Saturday and Sunday). You can use any tool (e.g. Excel, Python, JavaScript, manual calculation).
from datetime import datetime, timedelta
start_date = datetime.strptime("2024-02-24", "%Y-%m-%d")
end_date = datetime.strptime("2024-09-02", "%Y-%m-%d")
business_days_count = 0
current_date = start_date
while current_date <= end_date:
    if current_date.weekday() < 5:  # Monday=0, Sunday=6
        business_days_count += 1
    current_date += timedelta(days=1)
print(business_days_count)