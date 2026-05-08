import os

import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from dotenv import load_dotenv
from huggingface_hub  import AsyncInferenceClient
load_dotenv()

bot_token = os.getenv("BOT_KEY")

if not bot_token:
    exit("Error env")
client = AsyncInferenceClient(
    model="meta-llama/Meta-Llama-3-8B-Instruct",
    token=os.getenv("AI")
)

bot = Bot(bot_token)
dp = Dispatcher()

async def get_gemini_idea(prompt: str) -> str:
    try:
        print("start response")
        system_prompt = f"Ты - креативный помощник. Сгенерируй идеи на основе этого запроса на русском языке"
        response = await client.chat_completion(
            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )
        
        print("end response")
        return response.choices[0].message.content
    except Exception as e:
        print(f"error: gemini error response: {e}")
        return f"Извини, произошла ошибка при генерации идей"

@dp.message(Command("start"))
async def on_start(message):
    await message.answer("Привет! Напиши тему, и я набрасаю крутых идей")

@dp.message()
async def dispatch_message(message):
    print("start dispatch")
    await bot.send_chat_action(message.chat.id, action="typing")

    ideas = await get_gemini_idea(message.text)

    await message.answer(ideas)
    print("end dispatch")
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Bot is down")