import base64
import requests
from config import (
    VKPLAY_CLIENT_ID,
    VKPLAY_CLIENT_SECRET,
    VKPLAY_AUTH_CODE,
)


def get_access_token():

    # 🔧 Настройки
    CLIENT_ID = VKPLAY_CLIENT_ID
    CLIENT_SECRET = VKPLAY_CLIENT_SECRET
    CODE = VKPLAY_AUTH_CODE
    REDIRECT_URI = ""

    # Формируем заголовок Authorization
    auth_header = base64.b64encode(f"{CLIENT_ID}:{CLIENT_SECRET}".encode()).decode()
    HEADERS = {
        "Authorization": f"Basic {auth_header}",
        "Content-Type": "application/x-www-form-urlencoded"
    }

    # Данные запроса
    data = {
        "grant_type": "authorization_code",
        "code": CODE,
        "redirect_uri": REDIRECT_URI
    }

    # POST-запрос для получения access_token
    response = requests.post("https://api.live.vkvideo.ru/oauth/server/token", headers=HEADERS, data=data)

    if response.status_code == 200:
        token_info = response.json()
        access_token = token_info["access_token"]
        refresh_token = token_info.get("refresh_token")
        expires_in = token_info["expires_in"]

        print("✅ Access token:", access_token)
        print("🔄 Refresh token:", refresh_token)
        print("⏳ Expires in:", expires_in, "seconds")
    else:
        print("⚠️ Ошибка получения токена:", response.text)

get_access_token()