import random
from typing import Optional
from datetime import date, timedelta


def get_two_random_bengali_dates(seed: Optional[int] = 42) -> tuple:
    """Return two random dates within today and 2 months from today, formatted in Bengali."""

    bengali_months = {
        1: "জানুয়ারি",
        2: "ফেব্রুয়ারি",
        3: "মার্চ",
        4: "এপ্রিল",
        5: "মে",
        6: "জুন",
        7: "জুলাই",
        8: "আগস্ট",
        9: "সেপ্টেম্বর",
        10: "অক্টোবর",
        11: "নভেম্বর",
        12: "ডিসেম্বর",
    }

    today = date.today()

    # Calculate date 2 months from today
    year = today.year
    month = today.month + 2

    if month > 12:
        month -= 12
        year += 1

    # Get the last day of the target month
    if month == 12:
        next_month = date(year + 1, 1, 1)
    else:
        next_month = date(year, month + 1, 1)

    last_date = next_month - timedelta(days=1)

    # Ensure last_date is at least 15 days after today
    if (last_date - today).days < 15:
        last_date = today + timedelta(days=60)

    delta_days = (last_date - today).days

    # Randomly pick two days in the range
    rand_days_1 = random.randint(0, max(0, delta_days - 15))
    rand_days_2 = random.randint(max(0, delta_days - 15), delta_days)

    # Compute actual date objects
    random_date_1 = today + timedelta(days=rand_days_1)
    random_date_2 = today + timedelta(days=rand_days_2)

    # Convert to Bengali formatted dates
    date_str_1 = f"{random_date_1.day} {bengali_months[random_date_1.month]}"
    date_str_2 = f"{random_date_2.day} {bengali_months[random_date_2.month]}"

    return date_str_1, date_str_2
