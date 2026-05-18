from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
import os
import json
#模型初始化
llm = ChatOpenAI(
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    model="qwen-plus",
    temperature=0.1,
)
# 风格指令映射
STYLE_MAP = {
    "casual": "使用日常口语化表达，像朋友之间的聊天",
    "formal": "使用正式、严谨的表达，适合商务场合",
    "normal": "使用标准、自然的表达 ",
}

prompt_template = ChatPromptTemplate.from_messages(
    [
        ("system", (
            "你是一个专业的翻译引擎。\n"
            "翻译风格：{style_instruction}\n"
            "规则：准确传达原文含义，专有名词保留原文。\n"
            "你必须用以下 JSON 格式返回，严格遵守：\n"
            '{{"translated_text": "译文内容"}}\n'
          "不要返回任何 JSON 之外的文字。"
        )),
        ("user","翻译：{text}")
    ]
)
def translate(text, style) -> str:
    """
    翻译文本，返回译文。失败时抛异常，由路由层统一捕获。
    """
    style_instruction = STYLE_MAP.get(style, STYLE_MAP["normal"])
 
    messages = prompt_template.format_messages(
        text=text,
        style_instruction=style_instruction
    )
    response = llm.invoke(messages)
    raw = response.content.strip()
    try:
        res = json.loads(raw)
        return res["translated_text"]
    except json.JSONDecodeError:
          # 解析失败，兜底返回原文
          return raw