import os
API_KEY = os.getenv("COUPON_API_KEY")
def discount(total): return total - 20 if total >= 100 else total
