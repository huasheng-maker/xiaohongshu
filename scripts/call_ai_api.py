"""统一封装 AI API 调用，支持任意兼容 OpenAI 接口的后端。"""
from openai import OpenAI


def call_ai_api(
    api_key: str,
    api_base: str,
    model: str,
    messages: list[dict],
    temperature: float = 0.8,
    max_tokens: int = 2000,
) -> str:
    client = OpenAI(api_key=api_key, base_url=api_base)
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature,
        max_tokens=max_tokens,
    )
    return response.choices[0].message.content.strip()
