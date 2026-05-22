"""模拟小红书网页端登录，保存 Cookies 以便后续请求复用。"""
import os
import time
import json
import pickle
from scripts.build_headers import build_headers
from scripts.random_delay import random_delay

import requests

LOGIN_URL = "https://edith.xiaohongshu.com/api/sns/web/v1/login/email"


def login_xiaohongshu(username: str, password: str, cookie_path: str) -> requests.Session:
    """
    使用账号密码模拟登录小红书。
    成功后将 Session cookies 序列化到 cookie_path，返回已认证的 Session。
    """
    session = requests.Session()
    session.headers.update(build_headers())

    # 尝试从文件恢复已有的 cookies
    if os.path.exists(cookie_path):
        try:
            with open(cookie_path, "rb") as f:
                session.cookies.update(pickle.load(f))
            if _check_login(session):
                return session
        except Exception:
            pass

    # 执行登录
    payload = {
        "email": username,
        "password": password,
        "source": "web",
    }

    try:
        random_delay(1, 3)
        resp = session.post(LOGIN_URL, json=payload, timeout=20)
        data = resp.json()

        if data.get("success"):
            os.makedirs(os.path.dirname(cookie_path), exist_ok=True)
            with open(cookie_path, "wb") as f:
                pickle.dump(session.cookies, f)
            return session

    except Exception as e:
        print(f"[登录失败] {e}")

    # 登录失败时，返回未认证 session（发布功能将不可用）
    print("[警告] 登录未成功，发布功能将不可用。请检查账号密码配置。")
    return session


def _check_login(session: requests.Session) -> bool:
    """检查当前 session 是否处于已登录状态。"""
    try:
        resp = session.get(
            "https://edith.xiaohongshu.com/api/sns/web/v1/user/me",
            headers=build_headers(),
            timeout=10,
        )
        return resp.status_code == 200 and resp.json().get("success", False)
    except Exception:
        return False
