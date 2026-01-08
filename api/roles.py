import asyncio

from .chat import send_chat_message
from config import CHANNEL_URL, BASE_URL, HEADERS


# === Получение списка ролей канала ===
async def get_channel_roles(session):
    url = f"{BASE_URL}/channel_roles"
    params = {"channel_url": CHANNEL_URL}
    async with session.get(url, headers=HEADERS, params=params) as resp:
        if resp.status != 200:
            print("⚠️ Ошибка при получении ролей:", await resp.text())
            return []
        data = (await resp.json()).get("data", {}).get("roles", [])
        print(f"🎭 Доступные роли ({len(data)}): {[r['name'] and r['id'] for r in data]}")
        return data


# === Выдача роли пользователю ===
async def give_user_role(session, user_id, role_id):
    url = f"{BASE_URL}/channel_roles/user/set"
    params = {"channel_url": CHANNEL_URL, "user_id": user_id}
    payload = {"roles": [{"id": role_id}]}
    async with session.post(url, headers=HEADERS, params=params, json=payload) as resp:
        if resp.status != 200 and resp.status != 502:
            print(f"⚠️ Ошибка при выдаче роли: {await resp.text()}")
        else:
            print(f"✅ Роль {role_id} выдана пользователю {user_id}")


# === Снятие всех ролей с пользователя ===
async def remove_user_roles(session, user_id):
    url = f"{BASE_URL}/channel_roles/user/set"
    params = {"channel_url": CHANNEL_URL, "user_id": user_id}
    payload = {"roles": []}
    async with session.post(url, headers=HEADERS, params=params, json=payload) as resp:
        if resp.status != 200 and resp.status != 502:
            print(f"⚠️ Ошибка при снятии ролей: {await resp.text()}")
        else:
            print(f"🧹 Все роли сняты с пользователя {user_id}")


async def remove_role_later(session, user_id, user_nick, stream_id, delay=3600):
    await asyncio.sleep(delay)
    print(f"🕒 Снимаем роль с {user_nick}")
    await remove_user_roles(session, user_id)
    await send_chat_message(session, f"🧹 {user_nick}, твоя временная роль снята.", stream_id)