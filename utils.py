def get_quadrant(x, y):
    """Визначає номер координатної чверті."""
    if x > 0 and y > 0:
        return "I"
    elif x < 0 and y > 0:
        return "II"
    elif x < 0 and y < 0:
        return "III"
    elif x > 0 and y < 0:
        return "IV"
    else:
        return "на осях координат"

def get_translations():
    """Словник для перекладів інтерфейсу (як у завданні)."""
    return {
        "uk": {
            "lang_name": "Українська",
            "result": "Точка A({x}, {y}) знаходиться в {q} координатній чверті",
            "save_msg": "Дані збережено в файл MyData.json"
        },
        "en": {
            "lang_name": "English",
            "result": "Point A({x}, {y}) is in the {q} quadrant",
            "save_msg": "Data saved to MyData.json"
        }
    }