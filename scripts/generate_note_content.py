"""根据热点关键词生成小红书笔记正文。"""
from scripts.call_ai_api import call_ai_api


def generate_note_content(
    keyword: str,
    title: str,
    api_key: str,
    api_base: str,
    model: str,
) -> str:
    prompt = _build_content_prompt(keyword, title)
    messages = [
        {"role": "system", "content": _system_prompt()},
        {"role": "user", "content": prompt},
    ]
    return call_ai_api(api_key, api_base, model, messages, temperature=0.85, max_tokens=1500)


def _system_prompt() -> str:
    return """你是小红书爆款笔记创作专家，擅长撰写有干货、有共鸣、易传播的笔记正文。
你的内容特点：
1. 开头用一句话抓住注意力（痛点、共鸣或反常识观点）
2. 中间分点列出干货，使用 emoji 作为项目符号
3. 语言口语化、真实自然，像朋友分享
4. 适当使用小红书流行语和网络热词
5. 结尾引导互动（提问、求点赞收藏等）
6. 善用空行和分段提升可读性"""


def _build_content_prompt(keyword: str, title: str) -> str:
    return f"""请围绕关键词「{keyword}」撰写一篇小红书笔记正文。
笔记标题为：{title}

要求：
- 字数控制在500-800字
- 内容要有实质性干货，不能空洞
- 语言风格贴近小红书年轻女性用户
- 适当使用 emoji 但不过度
- 结尾引导读者评论互动
- 直接输出正文，不要重复标题"""
