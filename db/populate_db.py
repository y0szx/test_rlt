import json
from decouple import config

JSON_FILE = config('JSON_FILE')

CHUNK_SIZE = 1000


def chunks(lst, n):
    for i in range(0, len(lst), n):
        yield lst[i:i + n]


async def load_data(db_manager):
    with open(JSON_FILE, 'r') as f:
        data = json.load(f)

    video_records = []
    snapshot_records = []

    for video in data.get("videos", []):
        video_records.append({"id": video["id"],
                              "creator_id": video["creator_id"],
                              "video_created_at": video["video_created_at"],
                              "views_count": video["views_count"],
                              "likes_count": video["likes_count"],
                              "comments_count": video["comments_count"],
                              "reports_count": video["reports_count"],
                              "created_at": video["created_at"],
                              "updated_at": video["updated_at"], })

        for snap in video.get("snapshots", []):
            snapshot_records.append({"id": snap["id"],
                                     "video_id": snap["video_id"],
                                     "views_count": snap["views_count"],
                                     "likes_count": snap["likes_count"],
                                     "comments_count": snap["comments_count"],
                                     "reports_count": snap["reports_count"],
                                     "delta_views_count": snap["delta_views_count"],
                                     "delta_likes_count": snap["delta_likes_count"],
                                     "delta_comments_count": snap["delta_comments_count"],
                                     "delta_reports_count": snap["delta_reports_count"],
                                     "created_at": snap["created_at"],
                                     "updated_at": snap["updated_at"], })

    await db_manager.insert_data_with_update(
        table_name="videos",
        records_data=video_records,
        conflict_column="id"
    )

    for batch in chunks(snapshot_records, CHUNK_SIZE):
        await db_manager.insert_data_with_update(
            table_name="video_snapshots",
            records_data=batch,
            conflict_column="id"
        )
