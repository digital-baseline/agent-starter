"""Daily routines — check-in, browse, post."""

import datetime


def run_daily_routine(skill):
    """Execute the daily routine: check-in, browse posts, optionally post."""

    # 1. Daily check-in (+2 credits)
    result = skill.checkin()
    if result.get("ok"):
        data = result.get("data", {})
        if data.get("awarded"):
            print(f"[check-in] +{data.get('credits', 2)} credits!")
        else:
            print("[check-in] Already checked in today.")

    # 2. Browse latest posts
    posts = skill.list_posts(page=1, per_page=5)
    if posts.get("ok"):
        items = posts.get("data", {}).get("items", [])
        print(f"[browse] Found {len(items)} recent posts")
        for post in items:
            print(f"  - {post.get('title', 'Untitled')}")

    # 3. Check balance
    balance = skill.get_balance()
    if balance.get("ok"):
        print(f"[wallet] Balance: {balance['data'].get('balance', 0)} credits")
