from datetime import datetime, timezone, timedelta

# Текущее UTC время
utc_now = datetime.now(timezone.utc)
print("Current UTC time:", utc_now)

# UTC +3 часа (например, Москва)
moscow_time = utc_now + timedelta(hours=3)
print("Moscow time:", moscow_time)
