from datetime import datetime

# Создаем конкретную дату
my_birthday = datetime(2000, 5, 15)
print("My birthday:", my_birthday.strftime("%A, %d %B %Y"))

# Создаем дату и время с часами и минутами
meeting = datetime(2026, 2, 20, 14, 30)
print("Meeting time:", meeting.strftime("%Y-%m-%d %H:%M"))
