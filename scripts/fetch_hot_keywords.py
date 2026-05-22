"""从小红书网页端搜索接口获取热门关键词及关联笔记。"""
import json
import requests
from scripts.build_headers import build_headers
from scripts.random_delay import random_delay

# 小红书网页端搜索建议接口（无需登录即可访问）
SUGGEST_URL = "https://edith.xiaohongshu.com/api/sns/web/v1/search/suggest"

# 备选：从公开热榜页面抓取
HOT_PAGE_URL = "https://www.xiaohongshu.com/explore"


def fetch_hot_keywords(count: int = 10) -> list[dict]:
    """
    获取当前热议关键词列表。
    返回示例：[{"keyword": "春季穿搭", "note_count": 12345}, ...]
    """
    session = requests.Session()
    keywords = []

    # 尝试从搜索建议接口获取热门关键词
    try:
        headers = build_headers()
        # 通过高频前缀词轮询获取搜索联想
        prefixes = ["穿搭", "美妆", "美食", "旅行", "健身", "家居",
                    "护肤", "母婴", "学习", "职场", "数码", "情感"]

        for prefix in prefixes:
            params = {"keyword": prefix}
            resp = session.get(
                SUGGEST_URL,
                headers=headers,
                params=params,
                timeout=15
            )

            if resp.status_code == 200:
                data = resp.json()
                if data.get("success") and data.get("data"):
                    for item in data["data"].get("suggest", []):
                        kw = item.get("text", "").strip()
                        if kw and kw not in [k["keyword"] for k in keywords]:
                            keywords.append({
                                "keyword": kw,
                                "note_count": item.get("note_count", 0),
                            })
            random_delay(2, 5)

    except Exception:
        pass

    # 如果接口获取失败，使用预设热门关键词兜底
    if not keywords:
        keywords = _fallback_keywords()

    # 按热度排序，返回前 count 条
    keywords.sort(key=lambda x: x.get("note_count", 0), reverse=True)
    return keywords[:count]


def _fallback_keywords() -> list[dict]:
    """当接口不可用时的兜底热门关键词列表。"""
    return [
        {"keyword": "今日穿搭", "note_count": 0},
        {"keyword": "护肤心得", "note_count": 0},
        {"keyword": "美食推荐", "note_count": 0},
        {"keyword": "旅行攻略", "note_count": 0},
        {"keyword": "家居好物", "note_count": 0},
        {"keyword": "学习打卡", "note_count": 0},
        {"keyword": "职场干货", "note_count": 0},
        {"keyword": "平价好物", "note_count": 0},
        {"keyword": "生活碎片", "note_count": 0},
        {"keyword": "变美小技巧", "note_count": 0},
    ]
