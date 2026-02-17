from datetime import datetime, timedelta
today = datetime.today()
future = today + timedelta(days=7)
print(future.date())
