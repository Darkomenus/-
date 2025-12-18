import json

чи_за_страна = {
    "название": "Франция",
    "столица": "Париж", 
    "население": 67000000
}

with open('country.json', 'w', encoding='utf-8') as файлик:
    json.dump(чи_за_страна, файлик, ensure_ascii=False, indent=4)

with open('country.json', 'r', encoding='utf-8') as файлик:
    загруженное_железо = json.load(файлик)

загруженное_железо["язык"] = "французский"

with open('country.json', 'w', encoding='utf-8') as файлик:
    json.dump(загруженное_железо, файлик, ensure_ascii=False, indent=4)

print("Файл успешно обновлен")