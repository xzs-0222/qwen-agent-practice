# -*- coding: utf-8 -*-
"""
Qwen-Agent 复现 · 第 2 步：RAG 文档问答

把文档路径传给 Assistant 的 files 参数，它会自动完成：
  解析文档 → 切分 → 向量检索 → 把相关片段拼进提示词 → 回答（可标来源）

运行：直接在 PyCharm 里点运行即可（config.py 已配好 Key）。
"""
import config
from qwen_agent.agents import Assistant

llm_cfg = {
    'model': 'qwen-plus',
    'model_server': 'dashscope',
    'api_key': config.DASHSCOPE_API_KEY,
}

# files= 传入你的文档，可传多个，例如 ['docs/a.txt', 'docs/b.pdf']
bot = Assistant(
    llm=llm_cfg,
    system_message='你是课程学习助手，只根据给定文档回答；文档里没有的内容就明确说不知道。',
    files=['docs/software_eng_notes.txt'],
)

# 这个问题只有文档里有答案，用来验证 RAG 是否真的检索到了内容
question = '软件工程大作业的截止时间是什么时候？'
messages = [{'role': 'user', 'content': question}]

print('问题：', question)
print('正在检索文档并生成回答……\n' + '=' * 50)
responses = bot.run_nonstream(messages=messages)
for msg in responses:
    content = msg['content'] if isinstance(msg, dict) else msg.content
    if content:
        print('🤖 回复：', content)
