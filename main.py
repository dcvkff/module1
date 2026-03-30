import json
import os
from utils import get_quadrant, get_translations

DATA_FILE = "MyData.json"

def main():
    translations = get_translations()
    
    # 2.3 Сценарій: читання даних (Приклад 2)
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            x, y = data['x'], data['y']
            lang = data.get('lang', 'uk')
            
            # Якщо мова некоректна, використовуємо українську
            t = translations.get(lang, translations['uk'])
            quadrant = get_quadrant(x, y)
            
            print(f"Мова: {t['lang_name']}")
            print(t['result'].format(x=int(x) if x.is_integer() else x, 
                                     y=int(y) if y.is_integer() else y, 
                                     q=quadrant))
                
        except Exception:
            run_input_mode(translations)
    else:
        # 2.2 Сценарій: введення даних (Приклад 1)
        run_input_mode(translations)

def run_input_mode(translations):
    try:
        # Введення координат (наприклад: -3 5)
        raw_input = input("Введіть координати точки A(x, y): ").split()
        x, y = map(float, raw_input)
        
        lang = input("Введіть мову інтерфейсу: ").strip().lower()
        
        # 2.4 Тип файлу: JSON (зручний для роботи)
        config = {"x": x, "y": y, "lang": lang}
        
        with open(DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump(config, f, ensure_ascii=False, indent=4)
        
        # Використовуємо українську для повідомлення про збереження за замовчуванням
        msg = translations.get(lang, translations['uk'])['save_msg']
        print(msg)
    except (ValueError, IndexError):
        print("Помилка: введіть координати через пробіл (наприклад: -3 5).")

if __name__ == "__main__":
    main()