import asyncio
import aiohttp
from api import (
    get_latest_stream,
    handle_reward_requests,
    handle_messages,
    get_channel_roles,
    get_channel_rewards
)


async def run_bot():
    async with aiohttp.ClientSession() as session:
        stream_id = await get_latest_stream(session)
        await get_channel_roles(session)
        await get_channel_rewards(session)
        if not stream_id:
            print("⏹️ Нет стримов. Бот завершает работу.")
            return
        task = [
            asyncio.create_task(handle_messages(session, stream_id)),
            asyncio.create_task(handle_reward_requests(session, stream_id))
        ]

        await asyncio.gather(*task)


# === Запуск ===
if __name__ == "__main__":
    asyncio.run(run_bot())

