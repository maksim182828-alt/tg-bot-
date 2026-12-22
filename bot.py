import os
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
import urllib.request
import random
from telethon import TelegramClient, events, Button

# Мини-сервер, чтобы Render видел, что бот жив, и не выключал его
class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Bot is running!")

def run_web():
    port = int(os.environ.get("PORT", 8080))
    HTTPServer(("0.0.0.0", port), HealthHandler).serve_forever()

threading.Thread(target=run_web, daemon=True).start()

API_ID = 39899757
API_HASH = '58a862a6ff206f8fcdc43c7a134886cd'
BOT_TOKEN = '8371893348:AAHXdWc2Cc_lMK772DLNzUTNL38bBQdibWM'

bot = TelegramClient('cloud_bot_session', API_ID, API_HASH).start(bot_token=BOT_TOKEN)

main_menu = [
    [Button.text("🌤 Погода в Витебске", resize=True), Button.text("🎲 Случайный факт", resize=True)],
    [Button.text("⚡ Заряд мотивации", resize=True)]
]

@bot.on(events.NewMessage(pattern='/start'))
async def start_handler(event):
    await event.respond(
        "Здарова! Я твой личный Python-бот, теперь я работаю в облаке Render!\nЖми на любую кнопку:",
        buttons=main_menu
    )

@bot.on(events.NewMessage)
async def message_handler(event):
    text = event.raw_text
    if text == "🌤 Погода в Витебске":
        await event.respond("Смотрю погоду за окном...")
        try:
            url = "https://wttr.in"
            req = urllib.request.Request(url, headers={'User-Agent': 'curl/7.68.0'})
            weather = urllib.request.urlopen(req, timeout=5).read().decode('utf-8').strip()
            await event.respond(f"📍 **Витебск сейчас:**\n{weather}")
        except Exception:
            await event.respond("Не удалось загрузить погоду, попробуй через пару секунд.")
    elif text == "🎲 Случайный факт":
        facts = [
            "Язык Python назван в честь комедийного шоу «Монти Пайтон», а не в честь змеи.",
            "Первый компьютерный баг в истории был настоящим мотыльком, застрявшим в реле в 1947 году.",
            "Этот бот работает на сервере в облаке, даже когда твой телефон сдан в школе."
        ]
        await event.respond(f"💡 **Факт дня:**\n{random.choice(facts)}")
    elif text == "⚡ Заряд мотивации":
        quotes = [
            "До зимних каникул осталось совсем чуть-чуть — держись!",
            "Кто собирает проекты в 15 лет, к 18 имеет огромную фору перед сверстниками.",
            "Шаг за шагом — и всё сложится как надо."
        ]
        await event.respond(f"🔥 {random.choice(quotes)}")

print("Бот успешно запущен на Render!")
bot.run_until_disconnected()
