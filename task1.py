print("Задание 1")

logs = [
    "INFO: Service started",
    "ERROR: Connection timeout",
    "WARNING: CPU usage high",
    "ERROR: Disk full",
    "INFO: Health check passed",
    "ERROR: Out of memory"
]

error_count = 0
error_list = []

for line in logs:
    # Приводим к нижнему регистру для надежности поиска
    if "error" in line.lower():
        error_count += 1
        error_list.append(line)

# 1. Выводим количество ошибок
print(f"Количество строк с ERROR: {error_count}")

# 2. Выводим только строки с ошибками
print("Список ошибок:")
for err in error_list:
    print(f" - {err}")

# 3. Условие по общему количеству ошибок
if error_count > 2:
    print("Срочно чиним прод!")
else:
    print("Пока держимся")
