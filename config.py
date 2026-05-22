"""
小红书自动发布Agent - 配置文件
将敏感信息写入 .env 文件，不要直接修改此文件中的密钥。
"""
import os
from dotenv import load_dotenv

load_dotenv()

# --- 小红书账号 ---
XHS_USERNAME = os.getenv("XHS_USERNAME", "")
XHS_PASSWORD = os.getenv("XHS_PASSWORD", "")

# --- AI API（兼容 OpenAI 格式） ---
AI_API_KEY = os.getenv("AI_API_KEY", "")
AI_API_BASE = os.getenv("AI_API_BASE", "https://api.openai.com/v1")
AI_MODEL = os.getenv("AI_MODEL", "gpt-4o")

# --- 爬虫配置 ---
# 小红书搜索 API（网页端公开接口）
XHS_SEARCH_URL = "https://edith.xiaohongshu.com/api/sns/web/v1/search/notes"
# 请求间隔范围（秒），防止触发反爬
MIN_REQUEST_INTERVAL = 3
MAX_REQUEST_INTERVAL = 8
# 最大重试次数
MAX_RETRIES = 3

# --- 发布配置 ---
# 每日发布时间（24小时制）
PUBLISH_HOUR = 10
PUBLISH_MINUTE = 0
# 每天发布笔记数量
DAILY_NOTE_COUNT = 1

# --- 内容生成 ---
# 生成笔记时参考的热点数量
TOP_N_TRENDS = 5
# 笔记最大字数
MAX_NOTE_LENGTH = 1000

# --- 路径 ---
COOKIES_DIR = os.path.join(os.path.dirname(__file__), "cookies")
HISTORY_DIR = os.path.join(os.path.dirname(__file__), "history")
LOGS_DIR = os.path.join(os.path.dirname(__file__), "logs")
