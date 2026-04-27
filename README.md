# 🎵 UpSound Yandex Music Bot

Telegram-бот, который принимает ссылку на трек в Яндекс.Музыке и возвращает информацию о нём.

## Что возвращает бот
- 🎵 Название трека
- 👤 Артист(ы)
- ⏱ Длительность
- 🖼 Ссылка на обложку

## Установка и запуск

### 1. Клонировать / скачать файлы

### 2. Установить зависимости
```bash
pip install -r requirements.txt
```

### 3. Получить токен бота
- Открой @BotFather в Telegram
- Создай нового бота командой `/newbot`
- Скопируй выданный токен

### 4. Запустить бота

**Linux/macOS:**
```bash
export TELEGRAM_BOT_TOKEN="ВАШ_ТОКЕН_ЗДЕСЬ"
python3 bot.py
```

**Windows:**
```cmd
set TELEGRAM_BOT_TOKEN=ВАШ_ТОКЕН_ЗДЕСЬ
python bot.py
```

### 5. Запуск через systemd (на сервере, чтобы не падал)

Создать файл `/etc/systemd/system/upsound-bot.service`:
```ini
[Unit]
Description=UpSound Yandex Music Telegram Bot
After=network.target

[Service]
User=ubuntu
WorkingDirectory=/home/ubuntu/upsound_bot
Environment="TELEGRAM_BOT_TOKEN=ВАШ_ТОКЕН"
ExecStart=/usr/bin/python3 bot.py
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
```

Затем:
```bash
sudo systemctl daemon-reload
sudo systemctl enable upsound-bot
sudo systemctl start upsound-bot
sudo systemctl status upsound-bot
```

## Пример ссылки для теста
```
https://music.yandex.ru/album/3528719/track/16632452
```

## Технологии
- `python-telegram-bot` — фреймворк для Telegram ботов
- `yandex-music` — неофициальная Python-библиотека для Яндекс.Музыки