from config import CHANNEL_URL, BASE_URL, HEADERS


# === Получение информации о канале и последнего стрима ===
async def get_latest_stream(session):
    url = f"{BASE_URL}/channel"
    params = {"channel_url": CHANNEL_URL}
    async with session.get(url, headers=HEADERS, params=params) as resp:
        if resp.status != 200:
            print("⚠️ Ошибка при получении канала:", await resp.text())
            return None

        data = (await resp.json()).get("data", {})
        streams = data.get("streams", [])

        if not streams:
            print("❌ Стримы не найдены.")
            return None

        return streams[0]["id"]
