# Генератор с фильтром: выбираем только чётные числа
numbers = range(10)
evens = (x for x in numbers if x % 2 == 0)

print(list(evens))  # [0, 2, 4, 6, 8]

# Ещё пример: фильтруем строки по длине
words = ["apple", "dog", "banana", "cat"]
long_words = (w for w in words if len(w) > 3)
print(list(long_words))  # ['apple', 'banana']
