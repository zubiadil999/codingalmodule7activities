# Date and Time Operations

import datetime

print("🕒 Welcome to Date & Time Program")

# Get current date and time
now = datetime.datetime.now()

print("Current Date and Time:", now)

# Get only date
print("Today's Date:", now.date())

# Get only time
print("Current Time:", now.time())

# Extract parts
print("Year:", now.year)
print("Month:", now.month)
print("Day:", now.day)

print("Hour:", now.hour)
print("Minute:", now.minute)
print("Second:", now.second)

# Create a custom date
custom_date = datetime.date(2025, 1, 1)
print("Custom Date:", custom_date)

# Difference between two dates
today = datetime.date.today()
days_left = custom_date - today
print("Days left for New Year 2025:", days_left.days)
