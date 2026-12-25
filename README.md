# Qwen-Agent 复现与实践

基于 [Qwen-Agent](https://github.com/QwenLM/Qwen-Agent) 框架的复现与二次开发练习，包含三个可运行的示例。

## 内容

- `demo_01_basic.py` — 基础智能助手（Assistant）
- `demo_02_rag.py` — RAG 文档问答（文档解析 → 切分 → 关键词生成 → 向量检索 → 回答并标来源）
- `demo_03_custom_tool.py` — 自定义工具「课程表查询」（`@register_tool` + `BaseTool`，Function Calling 二次开发）
- `docs/` — 示例文档

## 运行环境

- Python 3.x
- 依赖安装：
  ```bash
  pip install -U "qwen-agent[rag]" numpy soundfile tqdm python-dateutil ipykernel -i https://mirrors.aliyun.com/pypi/simple/
  ```
- 大模型：阿里云百炼（DashScope）API

## 快速开始

1. 在 `config.py` 中填入你的百炼 API Key（该文件已被 `.gitignore` 忽略，不会提交）
2. 运行任意示例，例如：
   ```bash
   python demo_02_rag.py
   ```

## 说明

本项目为个人学习复现与二次开发，非 Qwen-Agent 官方代码。
