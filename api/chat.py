import asyncio
import random

from config import (BASE_URL, CHANNEL_URL, HEADERS)


GIFS = []

def get_random_gif():
    return random.choice(GIFS)

# === Получение сообщений из чата ===
async def get_chat_messages(session, limit=50):
    url = f"{BASE_URL}/chat/messages"
    params = {"channel_url": CHANNEL_URL, "limit": limit}
    async with session.get(url, headers=HEADERS, params=params) as resp:
        if resp.status != 200:
            print("⚠️ Ошибка при получении сообщений:", await resp.text())
            return []
        return (await resp.json()).get("data", {}).get("chat_messages", [])


# === Отправка сообщения ===
async def send_chat_message(session, text, stream_id):
    url = f"{BASE_URL}/chat/message/send"
    params = {"channel_url": CHANNEL_URL, "stream_id": stream_id}
    payload = {"parts": [{"text": {"content": text}}]}
    async with session.post(url, headers=HEADERS, params=params, json=payload) as resp:
        if resp.status != 200:
            print("⚠️ Ошибка при отправке сообщения:", await resp.text())
        else:
            print("✅ Сообщение отправлено:", text)


async def handle_messages(session, stream_id: str):

    last_message = await get_chat_messages(session, limit=1)
    last_message_time = last_message[0]['created_at']

    while True:
        try:
            messages = await get_chat_messages(session, limit=5)
            if not messages:
                await asyncio.sleep(1)
                continue


            new_messages = [m for m in messages if m["created_at"] > last_message_time]
            if not new_messages:
                await asyncio.sleep(1)
                continue

            for msg in new_messages:
                user_id = msg["author"]["id"]
                author = msg["author"]["nick"]
                text = " ".join(p["text"]["content"] for p in msg.get("parts", []) if "text" in p)
                print(f"[{author}] {text}")

                if "!гиф"  in text.lower() or "!gif"  in text.lower() or "!гифка" in text.lower():
                    gif_url = get_random_gif()
                    await send_chat_message(session, gif_url, stream_id)

                # --- Обработка приветствий ---
                if "!привет" in text.lower():
                    await send_chat_message(session, f"Привет, {author} !", stream_id)

            # --- Обновляем последний таймстамп ---
            last_message_time = max(m["created_at"] for m in new_messages)

        except Exception as e:
            print("⚠️ Ошибка при обработке сообщений:", e)

        await asyncio.sleep(1)