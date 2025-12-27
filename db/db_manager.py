import asyncpg
from decouple import config
from asyncpg_lite import DatabaseManager

PG_LINK = config('PG_LINK')
DELETION_PASSWORD = config('ROOT_PASS')

db_manager = DatabaseManager(
    db_url=PG_LINK, deletion_password=DELETION_PASSWORD
)


async def run_query(query):
    conn = await asyncpg.connect(dsn=PG_LINK)
    try:
        row = await conn.fetchrow(query)
        if row:
            return int(list(row.values())[0])
        return None
    finally:
        await conn.close()
