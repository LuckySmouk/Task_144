import requests
import os
from dotenv import load_dotenv

def send_to_telegram(text, bot_token, chat_id):
    """
    Отправляет текст в Telegram чат через бота
    """
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    
    # Используем json параметр вместо data для корректной отправки
    payload = {
        'chat_id': chat_id,
        'text': text,
        'parse_mode': 'HTML'
    }
    
    try:
        response = requests.post(url, json=payload, timeout=10)
        response.raise_for_status()
        
        result = response.json()
        if result.get('ok'):
            print("Сообщение успешно отправлено!")
            return True
        else:
            print(f"Ошибка API Telegram: {result.get('description')}")
            return False
            
    except requests.exceptions.HTTPError as e:
        if response.status_code == 400:
            print(f"Ошибка 400 (Bad Request): Проверьте chat_id и права бота")
            try:
                error_info = response.json()
                print(f"Детали ошибки: {error_info}")
            except:
                pass
        else:
            print(f"HTTP ошибка {response.status_code}: {e}")
        return False
    except requests.exceptions.RequestException as e:
        print(f"Ошибка соединения: {e}")
        return False
    except Exception as e:
        print(f"Произошла ошибка: {e}")
        return False

def read_text_file(file_path):
    """
    Читает текст из файла
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            return file.read()
    except FileNotFoundError:
        print(f"Файл {file_path} не найден!")
        return None
    except Exception as e:
        print(f"Ошибка при чтении файла: {e}")
        return None

def load_telegram_config():
    """
    Загружает конфигурацию из .env файла
    """
    # Загружаем переменные из .env файла
    load_dotenv()
    
    bot_token = os.getenv('TELEGRAM_BOT_TOKEN')
    chat_id = os.getenv('TELEGRAM_CHAT_ID')
    
    if not bot_token:
        print("Ошибка: TELEGRAM_BOT_TOKEN не найден в .env файле")
        return None, None
    
    if not chat_id:
        print("Ошибка: TELEGRAM_CHAT_ID не найден в .env файле")
        return None, None
    
    return bot_token, chat_id

if __name__ == "__main__":
    # Загрузка конфигурации из .env файла
    BOT_TOKEN, CHAT_ID = load_telegram_config()
    
    if not BOT_TOKEN or not CHAT_ID:
        print("Не удалось загрузить конфигурацию Telegram.")
        print("Создайте файл .env со следующими переменными:")
        print("TELEGRAM_BOT_TOKEN=ваш_токен_бота")
        print("TELEGRAM_CHAT_ID=ваш_id_чата")
        exit(1)
    
    # Путь к файлу с текстом (можно изменить)
    FILE_PATH = "message.txt"
    
    # Чтение текста из файла
    text = read_text_file(FILE_PATH)
    
    if text:
        print(f"Отправка сообщения в Telegram...")
        print(f"Длина текста: {len(text)} символов")
        
        # Если текст слишком длинный, разбиваем на части
        if len(text) > 4096:
            print("Текст слишком длинный (>4096 символов). Разбиваю на части...")
            parts = [text[i:i+4096] for i in range(0, len(text), 4096)]
            for i, part in enumerate(parts, 1):
                print(f"Отправка части {i}/{len(parts)}...")
                send_to_telegram(part, BOT_TOKEN, CHAT_ID)
        else:
            # Отправка в Telegram
            send_to_telegram(text, BOT_TOKEN, CHAT_ID)
    else:
        print("Не удалось прочитать текст из файла.")