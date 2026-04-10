import json
import argparse
from config import Config
from feishu_client import FeishuClient
from card_templates import create_simple_card, create_notification_card, create_multi_field_card


def send_text_message_demo():
    """发送文本消息演示"""
    print("=== 发送文本消息演示 ===")

    try:
        # 验证配置
        Config.validate()

        # 创建客户端（使用应用凭证）
        client = FeishuClient(use_bot=False)

        # 发送文本消息
        message = "这是一条来自Python Demo的测试消息！\n时间: 2026-04-10\n功能: 飞书群组消息发送演示"
        result = client.send_text_message(Config.CHAT_ID, message)

        if result["success"]:
            print(f"[OK] 文本消息发送成功！")
            print(f"   消息ID: {result['message_id']}")
            print(f"   请求ID: {result['request_id']}")
        else:
            print(f"[ERROR] 文本消息发送失败: {result.get('error', '未知错误')}")

    except ValueError as e:
        print(f"[ERROR] 配置错误: {e}")
        print("请检查 .env 文件中的配置")
    except Exception as e:
        print(f"[ERROR] 发送消息异常: {e}")


def send_card_message_demo():
    """发送卡片消息演示"""
    print("\n=== 发送卡片消息演示 ===")

    try:
        # 验证配置
        Config.validate()

        # 创建客户端（使用应用凭证）
        client = FeishuClient(use_bot=False)

        # 创建简单卡片
        card = create_simple_card(
            title="系统通知",
            content="**Python Demo运行成功**\n\n这是一条卡片消息演示\n[OK] 功能正常\n📊 状态良好",
            button_text="查看详情",
            button_url="https://open.feishu.cn"
        )

        # 发送卡片消息
        result = client.send_card_message(Config.CHAT_ID, card)

        if result["success"]:
            print(f"[OK] 卡片消息发送成功！")
            print(f"   消息ID: {result['message_id']}")
            print(f"   请求ID: {result['request_id']}")
        else:
            print(f"[ERROR] 卡片消息发送失败: {result.get('error', '未知错误')}")

    except ValueError as e:
        print(f"[ERROR] 配置错误: {e}")
        print("请检查 .env 文件中的配置")
    except Exception as e:
        print(f"[ERROR] 发送卡片消息异常: {e}")


def send_notification_card_demo():
    """发送通知卡片演示"""
    print("\n=== 发送通知卡片演示 ===")

    try:
        # 验证配置
        Config.validate()

        # 创建客户端（使用应用凭证）
        client = FeishuClient(use_bot=False)

        # 创建通知卡片
        card = create_notification_card(
            title="部署成功通知",
            content="**生产环境部署完成**\n\n- 服务: API Gateway\n- 版本: v2.1.0\n- 时间: 2026-04-10 22:30:00\n- 状态: [OK] 运行正常",
            level="success"
        )

        # 发送通知卡片
        result = client.send_card_message(Config.CHAT_ID, card)

        if result["success"]:
            print(f"[OK] 通知卡片发送成功！")
            print(f"   消息ID: {result['message_id']}")
            print(f"   请求ID: {result['request_id']}")
        else:
            print(f"[ERROR] 通知卡片发送失败: {result.get('error', '未知错误')}")

    except ValueError as e:
        print(f"[ERROR] 配置错误: {e}")
        print("请检查 .env 文件中的配置")
    except Exception as e:
        print(f"[ERROR] 发送通知卡片异常: {e}")


def get_chat_info_demo():
    """获取群组信息演示"""
    print("\n=== 获取群组信息演示 ===")

    try:
        # 验证配置
        Config.validate()

        # 创建客户端（使用应用凭证）
        client = FeishuClient(use_bot=False)

        # 获取群组信息
        result = client.get_chat_info(Config.CHAT_ID)

        if result["success"]:
            print(f"[OK] 群组信息获取成功！")
            print(f"   群组ID: {result['chat_id']}")
            print(f"   群组名称: {result['name']}")
            print(f"   群组描述: {result.get('description', '无')}")
            print(f"   群主ID: {result.get('owner_id', '未知')} ({result.get('owner_id_type', '未知类型')})")
            print(f"   群组类型: {result.get('chat_type', '未知')}")
            print(f"   成员数量: {result.get('user_count', 0)}")
            print(f"   请求ID: {result['request_id']}")
        else:
            print(f"[ERROR] 获取群组信息失败: {result.get('error', '未知错误')}")

    except ValueError as e:
        print(f"[ERROR] 配置错误: {e}")
        print("请检查 .env 文件中的配置")
    except Exception as e:
        print(f"[ERROR] 获取群组信息异常: {e}")


def test_bot_mode():
    """测试机器人模式"""
    print("\n=== 测试机器人模式 ===")

    try:
        # 验证配置（检查机器人凭证）
        if not Config.BOT_APP_ID or not Config.BOT_APP_SECRET:
            print("[WARN]  机器人凭证未配置，跳过机器人模式测试")
            print("   请设置 FEISHU_BOT_APP_ID 和 FEISHU_BOT_APP_SECRET")
            return

        Config.validate()

        # 创建客户端（使用机器人凭证）
        client = FeishuClient(use_bot=True)

        # 发送简单消息
        message = "这是一条来自机器人的测试消息！🤖"
        result = client.send_text_message(Config.CHAT_ID, message)

        if result["success"]:
            print(f"[OK] 机器人消息发送成功！")
            print(f"   消息ID: {result['message_id']}")
            print(f"   请求ID: {result['request_id']}")
        else:
            print(f"[ERROR] 机器人消息发送失败: {result.get('error', '未知错误')}")

    except ValueError as e:
        print(f"[ERROR] 配置错误: {e}")
    except Exception as e:
        print(f"[ERROR] 机器人模式测试异常: {e}")


def show_config_info():
    """显示配置信息"""
    print("=== 当前配置信息 ===")
    print(f"应用ID: {Config.APP_ID or '未设置'}")
    print(f"应用密钥: {'*' * 8 if Config.APP_SECRET else '未设置'}")
    print(f"机器人应用ID: {Config.BOT_APP_ID or '未设置'}")
    print(f"机器人应用密钥: {'*' * 8 if Config.BOT_APP_SECRET else '未设置'}")
    print(f"群组ID: {Config.CHAT_ID or '未设置'}")


def main():
    """主函数"""
    parser = argparse.ArgumentParser(description="飞书消息发送演示程序")
    parser.add_argument("--text", action="store_true", help="发送文本消息")
    parser.add_argument("--card", action="store_true", help="发送卡片消息")
    parser.add_argument("--notification", action="store_true", help="发送通知卡片")
    parser.add_argument("--info", action="store_true", help="获取群组信息")
    parser.add_argument("--bot", action="store_true", help="测试机器人模式")
    parser.add_argument("--config", action="store_true", help="显示配置信息")
    parser.add_argument("--all", action="store_true", help="运行所有演示")

    args = parser.parse_args()

    # 如果没有指定任何参数，显示帮助
    if not any(vars(args).values()):
        parser.print_help()
        return

    print("飞书消息发送演示程序")
    print("=" * 50)

    # 显示配置信息
    if args.config:
        show_config_info()
        return

    # 运行指定的演示
    if args.all:
        show_config_info()
        send_text_message_demo()
        send_card_message_demo()
        send_notification_card_demo()
        get_chat_info_demo()
        test_bot_mode()
    else:
        if args.text:
            send_text_message_demo()
        if args.card:
            send_card_message_demo()
        if args.notification:
            send_notification_card_demo()
        if args.info:
            get_chat_info_demo()
        if args.bot:
            test_bot_mode()

    print("\n" + "=" * 50)
    print("演示程序执行完成！")


if __name__ == "__main__":
    main()
