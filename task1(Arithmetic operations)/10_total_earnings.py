"""
Time and Work Earnings*
A worker earns ₹500 per day. He worked:

* 20 full days
* 5 half days

Task: Calculate total earnings.


"""

per_day_earning = 500

half_day_earning = per_day_earning // 2

full_days = 20

half_days = 5

print("Total earnings:",(per_day_earning * full_days) + (half_day_earning * half_days))