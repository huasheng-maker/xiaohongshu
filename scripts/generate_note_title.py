"""根据热点关键词生成小红书风格笔记标题。"""
from scripts.call_ai_api import call_ai_api


def generate_note_title(
    keyword: str,
    api_key: str,
    api_base: str,
    model: str,
) -> str:
    prompt = _build_title_prompt(keyword)
    messages = [
        {"role": "system", "content": _system_prompt()},
        {"role": "user", "content": prompt},
    ]
    return call_ai_api(api_key, api_base, model, messages, temperature=0.9, max_tokens=100)


def _system_prompt() -> str:
    return """你是小红书爆款笔记创作专家，擅长撰写吸引眼球、互动率高的标题。
你的标题特点：
1. 使用 emoji 增加视觉冲击力
2. 包含数字制造紧迫感（如"3个方法""第5个绝了"）
3. 使用感叹号和疑问句引发好奇
4. 字数控制在20字以内
5. 口语化、贴近年轻女性用户"""


def _build_title_prompt(keyword: str) -> str:
    return f"""请围绕关键词「{keyword}」生成一个小红书风格的爆款笔记标题。
要求：直接输出标题文本，不要加引号或任何前缀说明。"""
