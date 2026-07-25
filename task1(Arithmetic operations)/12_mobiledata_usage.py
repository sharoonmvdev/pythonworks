"""
Mobile Data Usage*
A user has a 2GB/day data plan for 28 days.

Task:

* Calculate total data available in the month
* If the user consumes 1.5GB daily, calculate remaining data at the end

"""

data_per_day = 2

days = 28

used_per_day = 1.5

used_per_month = used_per_day * days

total_avail_data = data_per_day * days

print("Total data available in a month:",total_avail_data)

print("Remaining data after consumption at the month end:",total_avail_data - used_per_month)

