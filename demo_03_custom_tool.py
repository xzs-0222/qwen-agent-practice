# -*- coding: utf-8 -*-
"""
Qwen-Agent 复现 · 第 3 步：自定义工具（二次开发）

这里自己写了一个「课程表查询」工具，演示：
  模型识别用户意图 → 以结构化参数调用我们的工具 → 拿到结果 → 组织成回答

运行：直接在 PyCharm 里点运行即可。
"""
import config
from qwen_agent.agents import Assistant
from qwen_agent.tools.base import BaseTool, register_tool


# 1) 用 @register_tool 注册一个自定义工具
@register_tool('course_schedule')
class CourseSchedule(BaseTool):
    description = '查询某一天的课程表，返回当天的课程和时间安排'
    # 参数用 JSON Schema 描述，模型会照这个填参数
    parameters = {
        'type': 'object',
        'properties': {
            'weekday': {
                'description': '要查询的星期几，例如：周一、周二、周三、周四、周五',
                'type': 'string',
            }
        },
        'required': ['weekday'],
    }

    def call(self, params, **kwargs):
        params = self._verify_json_format_args(params)
        weekday = params['weekday'].strip()
        # 这里是你的真实逻辑；示例用一张字典表模拟课表数据
        schedule = {
            '周一': '高等数学(8:00-9:40)、大学英语(10:00-11:40)、Python程序设计(14:00-15:40)',
            '周二': '数据结构(8:00-9:40)、数据库原理(14:00-15:40)',
            '周三': '操作系统(10:00-11:40)、体育(16:00-17:40)',
            '周四': '计算机网络(8:00-9:40)、机器学习(14:00-15:40)',
            '周五': '软件工程(10:00-11:40)',
        }
        if weekday not in schedule:
            return f'没有找到「{weekday}」的课程安排，可查询范围是周一到周五。'
        return f'{weekday}的课程：{schedule[weekday]}'


# 2) 创建 Assistant，并把自定义工具传进去
llm_cfg = {
    'model': 'qwen-plus',
    'model_server': 'dashscope',
    'api_key': config.DASHSCOPE_API_KEY,
}

bot = Assistant(
    llm=llm_cfg,
    system_message='你是学生的课程助手，能帮学生查课表。',
    function_list=['course_schedule'],   # 传入刚注册的工具名
)

question = '我周二有什么课？'
messages = [{'role': 'user', 'content': question}]

print('问题：', question)
print('（这次模型需要自己判断去调用 course_schedule 工具）\n' + '=' * 50)
responses = bot.run_nonstream(messages=messages)
for msg in responses:
    content = msg['content'] if isinstance(msg, dict) else msg.content
    if content:
        print('🤖 回复：', content)
