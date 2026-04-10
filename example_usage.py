#!/usr/bin/env python3
"""
飞书消息发送示例脚本

这个脚本展示了如何使用飞书demo发送消息。
注意：运行前需要先配置 .env 文件。
"""

import os
import sys

# 添加当前目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def print_header(title):
    """打印标题"""
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


def example_1_basic_usage():
    """示例1: 基本用法"""
    print_header("示例1: 基本用法")

    print("1. 首先，复制环境变量配置文件:")
    print("   cp .env.example .env")
    print()
    print("2. 编辑 .env 文件，填写你的飞书配置:")
    print("   FEISHU_APP_ID=your_app_id")
    print("   FEISHU_APP_SECRET=your_app_secret")
    print("   FEISHU_CHAT_ID=your_chat_id")
    print()
    print("3. 显示当前配置:")
    print("   uv run python main.py --config")
    print()
    print("4. 发送文本消息:")
    print("   uv run python main.py --text")
    print()
    print("5. 发送卡片消息:")
    print("   uv run python main.py --card")


def example_2_advanced_usage():
    """示例2: 高级用法"""
    print_header("示例2: 高级用法")

    print("1. 发送通知卡片（支持不同级别）:")
    print("   uv run python main.py --notification")
    print()
    print("2. 获取群组信息:")
    print("   uv run python main.py --info")
    print()
    print("3. 使用机器人模式（需要配置机器人凭证）:")
    print("   uv run python main.py --bot")
    print()
    print("4. 运行所有演示:")
    print("   uv run python main.py --all")


def example_3_programmatic_usage():
    """示例3: 编程方式使用"""
    print_header("示例3: 编程方式使用")

    code = '''
# 导入必要的模块
from feishu_client import FeishuClient
from card_templates import create_simple_card, create_notification_card
import json

# 1. 发送文本消息
def send_text_demo():
    client = FeishuClient(use_bot=False)  # 使用应用凭证
    # client = FeishuClient(use_bot=True)   # 使用机器人凭证

    result = client.send_text_message(
        chat_id="your_chat_id",
        content="Hello from Python!\\nThis is a test message."
    )

    if result["success"]:
        print(f"Message sent successfully! ID: {result['message_id']}")
    else:
        print(f"Failed to send message: {result.get('error')}")

# 2. 发送卡片消息
def send_card_demo():
    client = FeishuClient(use_bot=False)

    # 创建简单卡片
    card = create_simple_card(
        title="系统通知",
        content="**任务执行完成**\\n\\n- 状态: 成功\\n- 时间: 2026-04-10\\n- 详情: 所有测试通过",
        button_text="查看报告",
        button_url="https://example.com/report"
    )

    result = client.send_card_message("your_chat_id", card)

    if result["success"]:
        print(f"Card sent successfully! ID: {result['message_id']}")
    else:
        print(f"Failed to send card: {result.get('error')}")

# 3. 发送通知卡片
def send_notification_demo():
    client = FeishuClient(use_bot=False)

    # 成功通知
    success_card = create_notification_card(
        title="部署成功",
        content="生产环境部署完成，服务运行正常。",
        level="success"
    )

    # 错误通知
    error_card = create_notification_card(
        title="系统告警",
        content="检测到异常错误，请立即处理。",
        level="danger"
    )

    # 发送成功通知
    result = client.send_card_message("your_chat_id", success_card)
    print(f"Success notification: {'OK' if result['success'] else 'Failed'}")

# 4. 获取群组信息
def get_chat_info_demo():
    client = FeishuClient(use_bot=False)

    result = client.get_chat_info("your_chat_id")

    if result["success"]:
        print(f"Chat Name: {result['name']}")
        print(f"Chat Description: {result.get('description', 'No description')}")
        print(f"Owner ID: {result.get('owner_id', 'Unknown')}")
    else:
        print(f"Failed to get chat info: {result.get('error')}")
'''

    print("在Python代码中直接使用:")
    print(code)


def example_4_integration_scenarios():
    """示例4: 集成场景"""
    print_header("示例4: 集成场景")

    print("1. CI/CD 流水线通知:")
    print("   - 构建成功/失败通知")
    print("   - 部署状态通知")
    print("   - 测试结果报告")
    print()
    print("2. 监控告警:")
    print("   - 系统异常告警")
    print("   - 服务宕机通知")
    print("   - 性能指标告警")
    print()
    print("3. 自动化任务通知:")
    print("   - 定时任务执行结果")
    print("   - 数据备份状态")
    print("   - 报表生成完成")
    print()
    print("4. 业务通知:")
    print("   - 新用户注册")
    print("   - 订单状态更新")
    print("   - 审批流程通知")


def example_5_troubleshooting():
    """示例5: 故障排除"""
    print_header("示例5: 故障排除")

    print("常见问题及解决方案:")
    print()
    print("1. 错误: '缺少必要的环境变量'")
    print("   解决方案: 检查 .env 文件是否配置正确")
    print()
    print("2. 错误: '权限不足' 或 '没有访问权限'")
    print("   解决方案:")
    print("   - 确认应用已发布")
    print("   - 检查应用权限配置")
    print("   - 确保机器人已添加到群组")
    print()
    print("3. 错误: '群组ID无效'")
    print("   解决方案:")
    print("   - 确认群组ID正确")
    print("   - 确保应用/机器人有访问该群组的权限")
    print()
    print("4. 消息发送成功但群组中看不到")
    print("   解决方案:")
    print("   - 检查是否发送到了正确的群组")
    print("   - 确认机器人已添加到群组")
    print("   - 检查消息内容是否符合格式要求")


def main():
    """主函数"""
    print_header("飞书消息发送Demo - 使用示例")

    print("这个Demo提供了完整的飞书消息发送功能，支持:")
    print("- 文本消息")
    print("- 卡片消息（多种模板）")
    print("- 应用凭证和机器人凭证两种模式")
    print("- 群组信息查询")
    print()

    examples = [
        ("基本用法", example_1_basic_usage),
        ("高级用法", example_2_advanced_usage),
        ("编程方式使用", example_3_programmatic_usage),
        ("集成场景", example_4_integration_scenarios),
        ("故障排除", example_5_troubleshooting),
    ]

    for i, (title, func) in enumerate(examples, 1):
        print(f"\n{i}. {title}")
        func()

    print_header("快速开始")
    print("1. 安装依赖: uv sync")
    print("2. 配置环境: cp .env.example .env")
    print("3. 编辑 .env 文件，填写你的飞书配置")
    print("4. 测试: uv run python main.py --config")
    print("5. 发送消息: uv run python main.py --text")
    print()
    print("详细文档请参考 README.md")


if __name__ == "__main__":
    main()