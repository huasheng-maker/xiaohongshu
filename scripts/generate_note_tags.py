"""根据笔记内容生成小红书话题标签。"""
from scripts.call_ai_api import call_ai_api


def generate_note_tags(
    keyword: str,
    content: str,
    api_key: str,
    api_base: str,
    model: str,
) -> list[str]:
    prompt = _build_tags_prompt(keyword, content)
    messages = [
        {"role": "system", "content": "你是小红书运营专家，擅长选择高曝光率的标签。"},
        {"role": "user", "content": prompt},
    ]
    raw = call_ai_api(api_key, api_base, model, messages, temperature=0.7, max_tokens=200)
    tags = [t.strip().lstrip("#") for t in raw.replace("\n", ",").split(",") if t.strip()]
    return tags[:8]


def _build_tags_prompt(keyword: str, content: str) -> str:
    return f"""请为以下小红书笔记生成 5-8 个相关标签，标签之间用英文逗号分隔。

关键词：{keyword}
笔记内容摘要：{content[:300]}

要求：
- 标签不带 # 号
- 包含1-2个大流量标签 + 精准标签的组合
- 直接输出标签，用逗号分隔，不要任何说明文字"""
