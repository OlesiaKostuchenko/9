import json
import os

DATA_FILE = "countries.json"
RESULT_FILE = "result.json"


def create_initial_file():
    if not os.path.exists(DATA_FILE):
        countries = [
            {"name": "Україна", "area": 603700, "population": 41, "continent": "Європа"},
            {"name": "Німеччина", "area": 357386, "population": 83, "continent": "Європа"},
            {"name": "Єгипет", "area": 1002450, "population": 109, "continent": "Африка"},
            {"name": "Китай", "area": 9596961, "population": 1412, "continent": "Азія"},
            {"name": "Японія", "area": 377975, "population": 125, "continent": "Азія"},
            {"name": "Бразилія", "area": 8515767, "population": 214, "continent": "Південна Америка"},
            {"name": "Канада", "area": 9984670, "population": 38, "continent": "Північна Америка"},
            {"name": "Індія", "area": 3287263, "population": 1429, "continent": "Азія"},
            {"name": "Нігерія", "area": 923768, "population": 227, "continent": "Африка"},
            {"name": "Австралія", "area": 7692024, "population": 26, "continent": "Австралія"}
        ]
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(countries, f, ensure_ascii=False, indent=4)


def load_data():
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)


def show_all():
    data = load_data()
    print("\nВміст JSON файлу:")
    for c in data:
        print(c)


def add_country():
    try:
        data = load_data()
        name = input("Назва країни: ")
        area = float(input("Площа: "))
        population = float(input("Населення (млн): "))
        continent = input("Континент: ")

        data.append({
            "name": name,
            "area": area,
            "population": population,
            "continent": continent
        })

        save_data(data)
        print("Країну додано.")
    except ValueError:
        print("Помилка введення даних.")


def delete_country():
    data = load_data()
    name = input("Назва країни для видалення: ")

    new_data = [c for c in data if c["name"] != name]

    if len(data) == len(new_data):
        print("Країну не знайдено.")
    else:
        save_data(new_data)
        print("Країну видалено.")


def search_by_field():
    field = input("Поле для пошуку (name / continent): ")
    value = input("Значення для пошуку: ")

    data = load_data()
    results = [c for c in data if str(c.get(field, "")).lower() == value.lower()]

    if results:
        print("\nРезультати пошуку:")
        for r in results:
            print(r)
    else:
        print("Нічого не знайдено.")


def find_africa_asia_and_save():
    data = load_data()
    result = [c for c in data if c["continent"] in ("Африка", "Азія")]

    with open(RESULT_FILE, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=4)

    if result:
        print("Країни Африки та Азії знайдено та записано у result.json")
    else:
        print("Країн Африки та Азії не знайдено.")


def menu():
    while True:
        print("\nМеню:")
        print("1 - Показати вміст JSON файлу")
        print("2 - Додати країну")
        print("3 - Видалити країну")
        print("4 - Пошук за полем")
        print("5 - Країни Африки та Азії (запис у JSON)")
        print("0 - Вихід")

        choice = input("Ваш вибір: ")

        if choice == "1":
            show_all()
        elif choice == "2":
            add_country()
        elif choice == "3":
            delete_country()
        elif choice == "4":
            search_by_field()
        elif choice == "5":
            find_africa_asia_and_save()
        elif choice == "0":
            print("Роботу завершено.")
            break
        else:
            print("Невірний вибір.")


create_initial_file()
menu()

