import json

# Пример JSON-данных
data = {
    "employees": [
        {"name": "Alice", "age": 30, "department": "HR"},
        {"name": "Bob", "age": 25, "department": "IT"},
        {"name": "Charlie", "age": 35, "department": "Finance"}
    ]
}

# Фильтруем сотрудников старше 28 лет
older_than_28 = [emp for emp in data["employees"] if emp["age"] > 28]
print(older_than_28)
# [{'name': 'Alice', 'age': 30, 'department': 'HR'}, {'name': 'Charlie', 'age': 35, 'department': 'Finance'}]

# Фильтруем сотрудников из IT отдела
it_employees = [emp["name"] for emp in data["employees"] if emp["department"] == "IT"]
print(it_employees)  # ['Bob']
