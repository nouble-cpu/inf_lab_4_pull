import json
#1
#2 строки
def csv_to_json(file_path, delimiter=',', line_delimiter='\n'):
    """
    Конвертируем CSV файл в JSON.

        file_path (str) - путь к CSV файлу
        delimiter (str) - разделитель значений (по умолчанию ';')
        line_delimiter (str) - разделитель строк (по умолчанию '\n')
    """
    with open(file_path, 'r', encoding='utf-8') as f:
        text = f.read()

    # Разбиваем содержимое на строки
    lines = text.strip().split(line_delimiter)     # strip() для удаления пробелов слева и справа (в нашем случ)

    if not lines:                                  # Если файл окажется пустым
        return []

    # Первая строка - заголовки
    headers = lines[0].split(delimiter)

    # Остальные строки - данные
    """
    Создаём словарь, сопоставляя каждому заголовку соответствующее значение.
    
    Если значений меньше, чем заголовков, заполняем недостающие пустыми строками.
    
    Добавляем словарь в результат.
    """
    result = []
    for line in lines[1:]:
        if not line.strip():  # пропускаем пустые строки
            continue

        values = line.split(delimiter)

        slovar = {}                                       # Создаём словарь для текущей строки
        for i, header in enumerate(headers):

            # вот тут как раз заполнение пустыми строками
            if i < len(values):
                slovar[header] = values[i]
            else:
                slovar[header] = ""

        result.append(slovar)

    return result


def print_json(data):
    """
    Выводит данные в формате JSON
        ensure_ascii - для сохранения исходного вида данных
        штвуте - отступы ( в нашем случае 4 по умолчанию)
    """
    json_str = json.dumps(data, ensure_ascii=False, indent=4)
    print(json_str)

