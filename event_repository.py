import os
from datetime import datetime, timezone
from supabase import create_client

SUPABASE_URL = os.environ["SUPABASE_URL"]
SUPABASE_SECRET_KEY = os.environ["SUPABASE_SECRET_KEY"]

supabase = create_client(
    SUPABASE_URL,
    SUPABASE_SECRET_KEY
)


class EventRepository:

    # すべての行事を取得
    def get_all_events(self):
        response = (
            supabase.table("events")
            .select("*")
            .order("event_date")
            .order("id")
            .execute()
        )
        return response.data

    # 指定期間の行事を取得
    def get_events_by_period(self, start_date, end_date):
        response = (
            supabase.table("events")
            .select("*")
            .gte("event_date", start_date)
            .lte("event_date", end_date)
            .order("event_date")
            .order("id")
            .execute()
        )
        return response.data

    # 行事を新規登録
    def add_event(self, event_date, title, description="", target="all"):
        response = (
            supabase.table("events")
            .insert({
                "event_date": event_date,
                "title": title,
                "description": description,
                "target": target
            })
            .execute()
        )
        return response.data

    # 行事を編集
    def update_event(self, event_id, event_date,
                     title, description="", target="all"):
        response = (
            supabase.table("events")
            .update({
                "event_date": event_date,
                "title": title,
                "description": description,
                "target": target,
                "updated_at": datetime.now(
                    timezone.utc
                ).isoformat()
            })
            .eq("id", event_id)
            .execute()
        )
        return response.data

    # 行事を削除
    def delete_event(self, event_id):
        response = (
            supabase.table("events")
            .delete()
            .eq("id", event_id)
            .execute()
        )
        return response.data