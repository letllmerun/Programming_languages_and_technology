import json
from pathlib import Path


FILE_NAME = Path(__file__).with_name("attendance.json")


# Загрузка данных из файла
def load_data():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Ошибка: файл с данными повреждён.")
        return []


# Сохранение данных в файл
def save_data(data):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)


# Добавление записи о посещаемости
def add_record(data):
    student = input("Введите имя студента: ").strip()

    if not student:
        print("Ошибка: имя не может быть пустым.")
        return

    print("Выберите статус:")
    print("1. Присутствовал")
    print("2. Отсутствовал")

    choice = input("Ваш выбор: ")

    if choice == "1":
        status = "present"
    elif choice == "2":
        status = "absent"
    else:
        print("Ошибка: неправильный статус.")
        return

    data.append({
        "student": student,
        "status": status
    })

    save_data(data)
    print("Запись успешно добавлена!")


# Просмотр всех записей
def show_records(data):
    if not data:
        print("Записей пока нет.")
        return

    print("\n--- Список посещаемости ---")

    for index, record in enumerate(data, start=1):
        if record["status"] == "present":
            status = "Присутствовал"
        else:
            status = "Отсутствовал"

        print(f"{index}. {record['student']} — {status}")


# Анализ посещаемости
def show_statistics(data):
    if not data:
        print("Нет данных для анализа.")
        return

    total = len(data)
    present = 0

    students = {}

    for record in data:
        name = record["student"]
        status = record["status"]

        if name not in students:
            students[name] = {
                "total": 0,
                "present": 0
            }

        students[name]["total"] += 1

        if status == "present":
            present += 1
            students[name]["present"] += 1

    percentage = present / total * 100

    print("\n--- Общая статистика ---")
    print("Всего записей:", total)
    print("Количество присутствий:", present)
    print(f"Общая посещаемость: {percentage:.2f}%")

    print("\n--- Посещаемость студентов ---")

    for name, info in students.items():
        student_percentage = (
            info["present"] / info["total"] * 100
        )

        print(
            f"{name}: {info['present']} из "
            f"{info['total']} — {student_percentage:.2f}%"
        )

        if student_percentage < 75:
            print("Внимание: низкая посещаемость!")


# Главная функция программы
def main():
    data = load_data()

    while True:
        print("\n===== АНАЛИЗ ПОСЕЩАЕМОСТИ =====")
        print("1. Добавить запись")
        print("2. Посмотреть все записи")
        print("3. Показать статистику")
        print("4. Выход")

        choice = input("Выберите действие: ")

        if choice == "1":
            add_record(data)

        elif choice == "2":
            show_records(data)

        elif choice == "3":
            show_statistics(data)

        elif choice == "4":
            print("Программа завершена.")
            break

        else:
            print("Ошибка: выберите число от 1 до 4.")


if __name__ == "__main__":
    main()