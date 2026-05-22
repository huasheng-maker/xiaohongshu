"""构建模拟正常浏览器请求的 HTTP 头，降低被反爬识别的风险。"""
import random
from fake_useragent import UserAgent


def build_headers(referer: str = "https://www.xiaohongshu.com/") -> dict:
    ua = UserAgent()
    return {
        "User-Agent": ua.random,
        "Accept": "application/json, text/plain, */*",
        "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
        "Accept-Encoding": "gzip, deflate, br",
        "Referer": referer,
        "Origin": "https://www.xiaohongshu.com",
        "Connection": "keep-alive",
        "Sec-Fetch-Dest": "empty",
        "Sec-Fetch-Mode": "cors",
        "Sec-Fetch-Site": "same-site",
        "Cache-Control": "no-cache",
    }
