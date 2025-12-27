import asyncio

from db.populate_db import load_data
from db.create_tables import create_tables
from db.db_manager import db_manager


async def create_and_populate_tables():
    await create_tables(db_manager)
    await load_data(db_manager)
    print("Данные успешно загружены!")


if __name__ == "__main__":
    asyncio.run(create_and_populate_tables())
