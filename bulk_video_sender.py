from telethon import TelegramClient
import asyncio
import os

api_id = 35181357   
api_hash = "249b30d940f4b4becf452da0c7101320"
bot_token = "8359864774:AAEC3yT14gaYXSDRV3ZhEQXWWBLjad7662w"

input_txt = "videos.txt"
send_chat = "me"  # @username/ chat id

async def main():
    client = TelegramClient("session", api_id, api_hash).start(bot_token=bot_token)

    if not os.path.exists(input_txt):
        print("videos.txt missing!")
        return

    with open(input_txt, "r") as f:
        links = [line.strip() for line in f if line.strip()]

    for link in links:
        try:
            print("Sending:", link)
            await client.send_file(send_chat, link)
        except Exception as e:
            print("Error:", e)

    print("Done!")

asyncio.run(main())
