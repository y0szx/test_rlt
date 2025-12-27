from sqlalchemy import BigInteger, String


async def create_tables(db_manager):
    async with db_manager:
        videos_columns = [
            {"name": "id", "type": String, "options": {"primary_key": True}},
            {"name": "creator_id", "type": String},
            {"name": "video_created_at", "type": String},
            {"name": "views_count", "type": BigInteger},
            {"name": "likes_count", "type": BigInteger},
            {"name": "comments_count", "type": BigInteger},
            {"name": "reports_count", "type": BigInteger},
            {"name": "created_at", "type": String},
            {"name": "updated_at", "type": String},
        ]

        video_snapshots_columns = [
            {"name": "id", "type": String, "options": {"primary_key": True}},
            {"name": "video_id", "type": String},
            {"name": "views_count", "type": BigInteger},
            {"name": "likes_count", "type": BigInteger},
            {"name": "comments_count", "type": BigInteger},
            {"name": "reports_count", "type": BigInteger},
            {"name": "delta_views_count", "type": BigInteger},
            {"name": "delta_likes_count", "type": BigInteger},
            {"name": "delta_comments_count", "type": BigInteger},
            {"name": "delta_reports_count", "type": BigInteger},
            {"name": "created_at", "type": String},
            {"name": "updated_at", "type": String},
        ]

        await db_manager.create_table(table_name="videos", columns=videos_columns)
        await db_manager.create_table(table_name="video_snapshots", columns=video_snapshots_columns)
