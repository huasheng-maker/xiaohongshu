"""模拟小红书网页端发布图文笔记。"""
import requests
from scripts.build_headers import build_headers
from scripts.random_delay import random_delay

PUBLISH_URL = "https://edith.xiaohongshu.com/api/sns/web/v1/note"


def publish_note(
    session: requests.Session,
    title: str,
    content: str,
    tags: list[str],
) -> bool:
    """
    使用已登录的 session 发布一篇图文笔记。
    返回 True 表示发布成功，False 表示发布失败。
    """
    headers = build_headers(referer="https://www.xiaohongshu.com/")
    headers["Content-Type"] = "application/json;charset=UTF-8"

    payload = {
        "title": title,
        "desc": content,
        "type": "normal",
        "post_status": "published",
        "topics": tags,
        "images": [],  # 图文笔记需先上传图片，此处为纯文本笔记
    }

    try:
        random_delay(2, 4)
        resp = session.post(PUBLISH_URL, headers=headers, json=payload, timeout=30)
        data = resp.json()

        if data.get("success"):
            note_id = data.get("data", {}).get("id", "")
            print(f"[发布成功] 笔记ID: {note_id}")
            return True
        else:
            print(f"[发布失败] {data.get('msg', '未知错误')}")
            return False

    except Exception as e:
        print(f"[发布异常] {e}")
        return False
