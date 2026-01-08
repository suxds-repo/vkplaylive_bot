import os
from dotenv import load_dotenv

# Загружаем .env
load_dotenv()

# OAuth / API настройки
VKPLAY_ACCESS_TOKEN = os.getenv("VKPLAY_ACCESS_TOKEN")
VKPLAY_CLIENT_ID = os.getenv("VKPLAY_CLIENT_ID")
VKPLAY_CLIENT_SECRET = os.getenv("VKPLAY_CLIENT_SECRET")
VKPLAY_REDIRECT_URI = os.getenv("VKPLAY_REDIRECT_URI")
VKPLAY_AUTH_CODE = os.getenv("VKPLAY_AUTH_CODE")
CHANNEL_URL="vampir8444"
# Базовые URL
BASE_URL = "https://apidev.live.vkvideo.ru/v1"
OAUTH_URL = "https://auth.live.vkvideo.ru/app/oauth2/authorize"

# Общие заголовки
HEADERS = {
    "Authorization": f"Bearer {VKPLAY_ACCESS_TOKEN}",
    "Content-Type": "application/json"
}


# Проверка на случай отсутствующих значений
def check_env():
    required = [
        "VKPLAY_CLIENT_ID",
        "VKPLAY_CLIENT_SECRET",
        "VKPLAY_REDIRECT_URI",
    ]
    for var in required:
        if not os.getenv(var):
            raise EnvironmentError(f"⚠️ Переменная окружения {var} не установлена!")
