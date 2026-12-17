import json


def save_and_load_records(target_path: str = "students.json") -> dict:
    records = {
        "Гладишев": ["Дмитро", "Сергійович", 2006],
        "Коваленко": ["Марія", "Іванівна", 2005],
        "Шевченко": ["Олександр", "Олександрович", 2006],
        "Бондаренко": ["Анна", "Петрівна", 2007],
        "Ткаченко": ["Максим", "Андрійович", 2005],
        "Кравченко": ["Софія", "Миколаївна", 2006],
        "Олійник": ["Артем", "Володимирович", 2006],
        "Мельник": ["Вікторія", "Олегівна", 2007],
        "Лисенко": ["Назар", "Вікторович", 2005],
        "Савченко": ["Дарина", "Юріївна", 2006],
    }

    with open(target_path, "w", encoding="utf-8") as wf:
        json.dump(records, wf, ensure_ascii=False, indent=4)

    print(f"Дані записано у файл {target_path} (UTF-8, ensure_ascii=False).\n")

    with open(target_path, "r", encoding="utf-8") as rf:
        return json.load(rf)


def main() -> None:
    loaded = save_and_load_records("students.json")
    print("=== Записи з JSON-файлу ===")
    for surname, profile in loaded.items():
        name, patronymic, birth_year = profile
        print(f"{surname} {name} {patronymic}, {birth_year} р.н.")


if __name__ == "__main__":
    main()
