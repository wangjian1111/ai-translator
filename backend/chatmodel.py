import os
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from langchain_core.messages import AIMessage
# 初始化模型

llm = ChatOpenAI(
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    model="qwen-plus",
    temperature=0.1,
)

# system prompt 定义翻译规则
system_msg = SystemMessage(
    content=(
        "你是一个翻译专家，你需要将输入的英文翻译成中文。"
        "准确且、简洁地翻译。"
        "请使用中文回答。"
        "专有名词保留原文不翻译"
    )
)

user_msg = HumanMessage(content="把下面内容翻译成英文：\n今天天气真好，我们去公园散步吧。")
response = llm.invoke([system_msg, user_msg])
print(response.content)

message = [
    SystemMessage(content="你是专业翻译引擎，只输出译文。"),
    HumanMessage(content="你好"),
    AIMessage(content="Hello"),          # 上一轮的模型回答
    HumanMessage(content="换一个更正式的说法"),
]

response = llm.invoke(message)
print(response.content)