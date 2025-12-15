import csv

input_file = "gdp_per_capita_2016.csv"
output_file = "filtered_gdp_2016.csv"

try:
    with open(input_file, mode="r", encoding="cp1252") as file:
        reader = csv.DictReader(file)
        data = list(reader)

        print("Вміст CSV файлу:\n")
        for row in data:
            print(row)

except FileNotFoundError:
    print("Помилка: файл не знайдено.")
    exit()
except Exception as e:
    print("Сталася помилка при відкритті файлу:", e)
    exit()

try:
    threshold = float(input("\nВведіть мінімальне значення GDP per capita (US$): "))
except ValueError:
    print("Помилка: введено нечислове значення.")
    exit()

filtered_data = []

for row in data:
    value = row["2016 [YR2016]"]

    if value != "" and value != "..":
        try:
            gdp = float(value)
            if gdp > threshold:
                filtered_data.append(row)
        except ValueError:
            pass

try:
    with open(output_file, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(filtered_data)

    print(f"\nРезультат записано у файл: {output_file}")

except Exception as e:
    print("Помилка при записі у файл:", e)
