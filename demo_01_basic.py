# -*- coding: utf-8 -*-
"""
Qwen-Agent 复现 · 第 1 步：跑通一个基础智能助手

怎么用（不用 PowerShell，也不用设置环境变量）：
  1. 先打开同目录下的 config.py，把里面的 Key 换成你自己的
  2. 回到 PyCharm，直接点绿色的运行按钮 ▶️
"""
import config
from qwen_agent.agents import Assistant

api_key = config.DASHSCOPE_API_KEY
if not api_key or api_key.startswith('sk-你的key'):
    print('❌ 请先打开 config.py，把里面的 "sk-你的key" 换成你的真实 Key')
    raise SystemExit(1)

# 大模型配置：走阿里云百炼（Qwen-Agent 原生接口，注册送免费额度）
llm_cfg = {
    'model': 'qwen-plus',       # 免费额度下推荐 qwen-plus；也可换 qwen-turbo
    'model_server': 'dashscope',
    'api_key': api_key,
}

# 创建 Assistant：它自带 Function Calling（工具调用）能力
bot = Assistant(llm=llm_cfg, system_message='你是一个乐于助人的中文助手。')

# 问一轮问题
messages = [{'role': 'user', 'content': '你好，请用一句话介绍你自己。'}]

print('正在调用大模型，请稍候……\n' + '=' * 50)
responses = bot.run_nonstream(messages=messages)
for msg in responses:
    content = msg['content'] if isinstance(msg, dict) else msg.content
    if content:
        print('🤖 回复：', content)
