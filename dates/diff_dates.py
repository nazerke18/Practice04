from datetime import datetime, timedelta
today = datetime.today()
future = today + timedelta(days=3)
diff = future - today
print(diff.days)
