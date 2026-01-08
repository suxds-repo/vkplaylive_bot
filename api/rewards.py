import asyncio

import aiohttp
from config import BASE_URL, CHANNEL_URL, HEADERS
from .roles import give_user_role, remove_role_later
from .chat import send_chat_message


REWARD_ROLE_MAP = {
    "": "",
}

ROLE_DURATION = 3600


async def get_reward_demands(session: aiohttp.ClientSession, limit: int = 20):
    url = f"{BASE_URL}/channel_point/reward/demands"
    params = {"channel_url": CHANNEL_URL, "limit": limit, "offset": 0}
    async with session.get(url, headers=HEADERS, params=params) as resp:
        if resp.status != 200:
            print("⚠️ Ошибка при получении запросов наград:", await resp.text())
            return []
        data = (await resp.json()).get("data", {})
        return data.get("demands", [])


async def accept_reward_demand(session: aiohttp.ClientSession, demand_id: int):
    url = f"{BASE_URL}/channel_point/reward/demand/accept"
    params = {"channel_url": CHANNEL_URL}
    payload = {"demands": [{"id": demand_id}]}
    async with session.post(url, headers=HEADERS, params=params, json=payload) as resp:
        if resp.status != 200:
            print("⚠️ Ошибка при принятии запроса награды:", await resp.text())


async def handle_reward_requests(session, stream_id):
    while True:
        try:
            demands = await get_reward_demands(session, limit=20)
            if not demands:
                await asyncio.sleep(1)
                continue

            for demand in demands:
                reward_id = demand["reward"]["id"]
                user_id = demand["user"]["id"]
                user_nick = demand["user"]["nick"]
                demand_id = demand["id"]

                if reward_id in REWARD_ROLE_MAP:
                    role_id = REWARD_ROLE_MAP[reward_id]
                    print(f"🏅 {user_nick} запросил награду {reward_id} → выдаём роль {role_id}")

                    await give_user_role(session, user_id, role_id)
                    await send_chat_message(session, f"✅ {user_nick}, тебе выдана роль! Она будет снята через {ROLE_DURATION // 60} мин.", stream_id)
                    await accept_reward_demand(session, demand_id)

                    asyncio.create_task(remove_role_later(session, user_id, user_nick, stream_id, delay=ROLE_DURATION))
        except Exception as e:
            print("⚠️ Ошибка в наградах:", e)

        await asyncio.sleep(5)  # пауза между проверками


async def get_channel_rewards(session):
    url = f"{BASE_URL}/channel_point/rewards"
    params = {"channel_url": CHANNEL_URL}
    async with session.get(url, headers=HEADERS, params=params) as resp:
        if resp.status != 200:
            print("⚠️ Ошибка при получении наград:", await resp.text())
            return []
        data = (await resp.json()).get("data", {})
        rewards = data.get("rewards", [])
        for r in rewards:
            print(f"Награда: {r['name']}, ID: {r['id']}, Цена: {r['price']}")
        return rewards
