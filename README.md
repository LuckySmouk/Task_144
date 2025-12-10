## 📧 1. Проверка MX-записей email-доменов (email_checker.py)

Скрипт проверяет валидность доменов email-адресов через проверку MX-записей.

### Что делает:
- Берет список email-адресов
- Для каждого адреса проверяет MX-записи домена
- Показывает статус: "валиден", "не существует" или "нет MX-записей"

### Как использовать:

1. **Установи зависимости:**
```bash
pip install dnspython
```

2. **Настрой список email-адресов:**
Открой файл `email_checker.py` и измени список `emails` в самом конце файла:
```python
emails = [
    "example@gmail.com",
    "test@mail.ru",
    # добавь свои email-адреса
]
```

3. **Запусти проверку:**
```bash
python email_checker.py
```

### Пример результата:
```
Проверка MX-записей для email-адресов:
==================================================

Проверка: spantmacwar@gmail.com
Проверка: mailmail@mail.ru
Проверка: test@example.com
Проверка: invalid@nonexistentdomain12345.com

Результаты:
==================================================
spantmacwar@gmail.com - домен валиден
mailmail@mail.ru - домен валиден
test@example.com - MX-записи отсутствуют или некорректны
invalid@nonexistentdomain12345.com - домен отсутствует
```

---

## 📱 2. Отправка сообщений в Telegram (telegram_sender.py)

Скрипт отправляет текст из файла в приватный Telegram-чат через бота.

### Что делает:
- Читает текст из текстового файла
- Отправляет его в Telegram через API бота
- Поддерживает длинные сообщения (разбивает на части)

### Настройка (шаг за шагом):

#### 1. Создай бота и получи токен:
1. Открой Telegram, найди @BotFather
2. Отправь `/newbot`
3. Придумай имя (например `MySenderBot`)
4. Получи токен (пример: `1234567890:ABCdefGhIJKlmNoPQRsTUVwxyZ`)

#### 2. Получи ID чата:
**Способ 1 (быстрый):**
1. Добавь бота в чат
2. Отправь любое сообщение в чат
3. Открой в браузере: `https://api.telegram.org/bot<ТВОЙ_ТОКЕН>/getUpdates`
4. Найди `"chat":{"id":-1001234567890}` в ответе

**Способ 2 (через скрипт):**
Создай файл `get_chat_id.py`:
```python
import requests

BOT_TOKEN = "ТВОЙ_ТОКЕН_ЗДЕСЬ"
response = requests.get(f'https://api.telegram.org/bot{BOT_TOKEN}/getUpdates')
print(response.json())
```
Запусти, отправь сообщение боту в чате, запусти снова.

#### 3. Установи зависимости:
```bash
pip install requests python-dotenv
```

#### 4. Создай файл настроек (.env):
Создай файл `.env` рядом со скриптом и добавь:
```env
TELEGRAM_BOT_TOKEN=твой_токен_бота
TELEGRAM_CHAT_ID=твой_id_чата
```

#### 5. Создай файл с текстом:
Создай файл `message.txt` в той же папке и напиши в нем текст.

#### 6. Запусти отправку:
```bash
python telegram_sender.py
```

### Если нужен другой файл:
```bash
python telegram_sender.py --file другой_файл.txt
```

---

## 💡 Полезные советы

### Для email_checker.py:
- MX-записи показывают, куда отправлять почту для домена
- Если домен "отсутствует" — его не существует в интернете
- Если "MX-записи отсутствуют" — домен есть, но почта на нем не работает

### Для telegram_sender.py:
- Telegram не принимает сообщения длиннее 4096 символов — скрипт сам разобьет на части
- Бот должен быть добавлен в чат и иметь право отправлять сообщения
- Если видишь ошибку 400 — проверь chat_id и права бота

---

## ⚠️ Возможные проблемы и решения

### Ошибка "No module named 'dns'"
```bash
pip install dnspython
```

### Ошибка "No module named 'dotenv'"
```bash
pip install python-dotenv
```

### Telegram: "Error 400: Bad Request"
1. Проверь, правильно ли скопировал chat_id
2. Убедись, что бот добавлен в чат
3. Проверь, что в чате можно отправлять сообщения

### Telegram: "Error 403: Forbidden"
Бота удалили из чата. Добавь его снова.

---

## 📁 Структура файлов проекта
```
project/
├── email_checker.py          # Проверка MX-записей
├── telegram_sender.py        # Отправка в Telegram
├── message.txt              # Текст для отправки (создай сам)
├── .env                     # Настройки Telegram (создай сам)
└── README.md               # Эта инструкция
```

---

## 🚀 Быстрый старт

1. **Скачай или скопируй оба скрипта**
2. **Для проверки email:**
   ```bash
   pip install dnspython
   # отредактируй список emails в email_checker.py
   python email_checker.py
   ```

3. **Для отправки в Telegram:**
   ```bash
   pip install requests python-dotenv
   # создай .env файл с токеном и chat_id
   # создай message.txt с текстом
   python telegram_sender.py
   ```

---

**Работает на Windows, Mac, Linux.** Нужен только Python 3.6+ и интернет.


## Ответ на первый вопрос - email_checker.py
## Ответ на второй вопрос - telegram_sender.py
## Ответ на третий вопрос - answer_3.txt