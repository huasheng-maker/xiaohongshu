"""将已发布的笔记记录到本地历史文件，避免重复发布相同内容。"""
import json
import os
from datetime import datetime


def save_to_history(history_dir: str, keyword: str, title: str, content: str, tags: list[str], success: bool):
    os.makedirs(history_dir, exist_ok=True)

    date_str = datetime.now().strftime("%Y-%m-%d")
    record = {
        "date": date_str,
        "timestamp": datetime.now().isoformat(),
        "keyword": keyword,
        "title": title,
        "content": content,
        "tags": tags,
        "success": success,
    }

    filepath = os.path.join(history_dir, f"{date_str}.json")
    existing = []
    if os.path.exists(filepath):
        with open(filepath, "r", encoding="utf-8") as f:
            try:
                existing = json.load(f)
            except json.JSONDecodeError:
                existing = []

    existing.append(record)
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(existing, f, ensure_ascii=False, indent=2)
