from aiogram import Router
from decouple import config
from openai import AsyncOpenAI
from aiogram.types import Message

from db.db_manager import run_query


OPENAI_API_KEY = config('OPENAI_API_KEY')
BASE_URL = config('API_BASE_URL')

client = AsyncOpenAI(api_key=OPENAI_API_KEY, base_url=BASE_URL)


SYSTEM_PROMPT = """
You are an assistant that generates ONLY valid PostgreSQL SQL queries.

Rules:
- Generate ONLY SELECT queries
- Do NOT use DELETE, UPDATE, INSERT, DROP
- Use only tables and columns listed below
- Return ONLY SQL, no explanations

Schema:
Таблица videos (итоговая статистика по ролику)
id — идентификатор видео;
creator_id — идентификатор креатора;
video_created_at — дата и время публикации видео;
views_count — финальное количество просмотров;
likes_count — финальное количество лайков;
comments_count — финальное количество комментариев;
reports_count — финальное количество жалоб;
служебные поля created_at, updated_at.

Таблица video_snapshots (почасовые замеры по ролику)
Каждый снапшот относится к одному видео и содержит:
id — идентификатор снапшота;
video_id — ссылка на соответствующее видео;
текущие значения: views_count, likes_count, comments_count, reports_count на момент замера;
приращения: delta_views_count, delta_likes_count, delta_comments_count, delta_reports_count — насколько изменилось значение с прошлого замера;
created_at — время замера (раз в час);
updated_at — служебное поле.
"""

msg_router = Router()


@msg_router.message()
async def handle_msg(message: Message):
    try:
        user_text = message.text
        if not user_text:
            await message.reply("Пожалуйста, отправьте текстовое сообщение.")
            return

        response = await client.chat.completions.create(
            model="groq/compound",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_text}
            ],
            max_tokens=200,
            temperature=0
        )

        sql_query = response.choices[0].message.content.strip()
        print(sql_query)
        if not sql_query.upper().startswith("SELECT"):
            await message.reply("Не удалось сгенерировать корректный SELECT-запрос.")
            return

        result = await run_query(sql_query)

        if not result:
            await message.reply("Запрос выполнен, но результат пустой.")
        else:
            await message.reply(str(result), parse_mode=None)

    except Exception as e:
        await message.reply(f"Произошла ошибка: {str(e)}")
