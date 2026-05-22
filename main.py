"""
小红书热点自动发布 Agent - 主入口
每天定时执行：获取热点 → 生成内容 → 发布笔记
"""
import os
import sys
import time
import random
import logging
from datetime import datetime

import schedule

import config
from scripts.fetch_hot_keywords import fetch_hot_keywords
from scripts.generate_note_title import generate_note_title
from scripts.generate_note_content import generate_note_content
from scripts.generate_note_tags import generate_note_tags
from scripts.login_xiaohongshu import login_xiaohongshu
from scripts.publish_note import publish_note
from scripts.save_to_history import save_to_history

# --- 日志配置 ---
os.makedirs(config.LOGS_DIR, exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler(
            os.path.join(config.LOGS_DIR, f"{datetime.now().strftime('%Y%m%d')}.log"),
            encoding="utf-8",
        ),
        logging.StreamHandler(sys.stdout),
    ],
)
logger = logging.getLogger(__name__)


def run_once():
    """执行一次完整的「热点发现 → 内容生成 → 发布」流程。"""
    logger.info("=" * 50)
    logger.info("开始执行每日发布任务")

    # --- 1. 获取热门关键词 ---
    logger.info("[1/5] 获取热门关键词...")
    keywords = fetch_hot_keywords(count=config.TOP_N_TRENDS)
    if not keywords:
        logger.error("未能获取热门关键词，任务终止")
        return

    chosen = random.choice(keywords)
    keyword = chosen["keyword"]
    logger.info(f"选中关键词: {keyword} (笔记数: {chosen.get('note_count', 'N/A')})")

    # --- 2. 生成标题 ---
    logger.info("[2/5] 生成笔记标题...")
    try:
        title = generate_note_title(
            keyword=keyword,
            api_key=config.AI_API_KEY,
            api_base=config.AI_API_BASE,
            model=config.AI_MODEL,
        )
        logger.info(f"标题: {title}")
    except Exception as e:
        logger.error(f"标题生成失败: {e}")
        return

    # --- 3. 生成正文 ---
    logger.info("[3/5] 生成笔记正文...")
    try:
        content = generate_note_content(
            keyword=keyword,
            title=title,
            api_key=config.AI_API_KEY,
            api_base=config.AI_API_BASE,
            model=config.AI_MODEL,
        )
        logger.info(f"正文长度: {len(content)} 字")
    except Exception as e:
        logger.error(f"正文生成失败: {e}")
        return

    # --- 4. 生成标签 ---
    logger.info("[4/5] 生成标签...")
    try:
        tags = generate_note_tags(
            keyword=keyword,
            content=content,
            api_key=config.AI_API_KEY,
            api_base=config.AI_API_BASE,
            model=config.AI_MODEL,
        )
        logger.info(f"标签: {', '.join(tags)}")
    except Exception as e:
        logger.error(f"标签生成失败: {e}")
        tags = [keyword]

    # --- 5. 登录并发布 ---
    logger.info("[5/5] 登录小红书并发布笔记...")
    success = False

    if not config.XHS_USERNAME or not config.XHS_PASSWORD:
        logger.warning("未配置小红书账号，跳过发布。内容已生成完毕。")
    else:
        try:
            cookie_path = os.path.join(config.COOKIES_DIR, "session.pkl")
            session = login_xiaohongshu(
                username=config.XHS_USERNAME,
                password=config.XHS_PASSWORD,
                cookie_path=cookie_path,
            )
            success = publish_note(session, title, content, tags)
        except Exception as e:
            logger.error(f"发布过程异常: {e}")

    # --- 6. 记录历史 ---
    save_to_history(
        history_dir=config.HISTORY_DIR,
        keyword=keyword,
        title=title,
        content=content,
        tags=tags,
        success=success,
    )

    status = "成功" if success else "未发布(仅生成内容)"
    logger.info(f"任务完成 - 状态: {status}")
    logger.info("=" * 50)


def main():
    """主函数：配置定时任务，到点自动执行。"""
    logger.info("小红书热点自动发布 Agent 启动")
    logger.info(f"计划发布时间: 每天 {config.PUBLISH_HOUR:02d}:{config.PUBLISH_MINUTE:02d}")

    if not config.AI_API_KEY:
        logger.error("请先配置 AI_API_KEY 环境变量（在 .env 文件中）")
        sys.exit(1)

    publish_time = f"{config.PUBLISH_HOUR:02d}:{config.PUBLISH_MINUTE:02d}"
    schedule.every().day.at(publish_time).do(run_once)

    logger.info(f"等待到 {publish_time} 执行...")

    while True:
        schedule.run_pending()
        time.sleep(30)


if __name__ == "__main__":
    # 支持直接运行（立即执行一次）
    if len(sys.argv) > 1 and sys.argv[1] == "--now":
        run_once()
    else:
        main()
