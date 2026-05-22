"""在两请求之间插入随机延迟，模拟人类浏览行为，避免触发频率限制。"""
import time
import random


def random_delay(min_seconds: float = 3, max_seconds: float = 8):
    delay = random.uniform(min_seconds, max_seconds)
    time.sleep(delay)
