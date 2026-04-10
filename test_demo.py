#!/usr/bin/env python3
"""
测试脚本 - 验证飞书demo的基本功能
"""

import sys
import os

# 添加当前目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def test_imports():
    """测试模块导入"""
    print("测试模块导入...")

    try:
        from config import Config
        print("[OK] config.py 导入成功")
    except ImportError as e:
        print(f"[ERROR] config.py 导入失败: {e}")
        return False

    try:
        from feishu_client import FeishuClient
        print("[OK] feishu_client.py 导入成功")
    except ImportError as e:
        print(f"[ERROR] feishu_client.py 导入失败: {e}")
        return False

    try:
        from card_templates import create_simple_card
        print("[OK] card_templates.py 导入成功")
    except ImportError as e:
        print(f"[ERROR] card_templates.py 导入失败: {e}")
        return False

    return True


def test_dependencies():
    """测试依赖包"""
    print("\n测试依赖包...")

    dependencies = [
        ("lark-oapi", "lark_oapi"),
        ("python-dotenv", "dotenv"),
        ("json", "json"),
        ("logging", "logging")
    ]

    all_ok = True
    for package_name, import_name in dependencies:
        try:
            if import_name == "json" or import_name == "logging":
                # 内置模块
                __import__(import_name)
            else:
                # 第三方模块
                __import__(import_name)
            print(f"[OK] {package_name} 可用")
        except ImportError as e:
            print(f"[ERROR] {package_name} 不可用: {e}")
            all_ok = False

    return all_ok


def test_config_structure():
    """测试配置结构"""
    print("\n测试配置结构...")

    try:
        from config import Config

        # 检查配置类属性
        expected_attrs = ['APP_ID', 'APP_SECRET', 'BOT_APP_ID', 'BOT_APP_SECRET', 'CHAT_ID', 'validate']

        for attr in expected_attrs:
            if hasattr(Config, attr):
                print(f"[OK] Config.{attr} 存在")
            else:
                print(f"[ERROR] Config.{attr} 不存在")
                return False

        # 测试validate方法
        try:
            Config.validate()
            print("[OK] Config.validate() 可调用")
        except ValueError as e:
            print(f"[WARN]  Config.validate() 抛出预期错误: {e}")
        except Exception as e:
            print(f"[ERROR] Config.validate() 抛出意外错误: {e}")
            return False

        return True

    except Exception as e:
        print(f"[ERROR] 测试配置结构失败: {e}")
        return False


def test_card_templates():
    """测试卡片模板"""
    print("\n测试卡片模板...")

    try:
        from card_templates import create_simple_card, create_notification_card, create_multi_field_card

        # 测试简单卡片
        simple_card = create_simple_card("测试标题", "测试内容", "测试按钮", "https://example.com")
        assert isinstance(simple_card, dict)
        assert "config" in simple_card
        assert "header" in simple_card
        assert "elements" in simple_card
        print("[OK] create_simple_card() 工作正常")

        # 测试通知卡片
        notification_card = create_notification_card("通知标题", "通知内容", "success")
        assert isinstance(notification_card, dict)
        assert "header" in notification_card
        print("[OK] create_notification_card() 工作正常")

        # 测试多字段卡片
        fields = [("字段1", "值1"), ("字段2", "值2")]
        multi_field_card = create_multi_field_card("多字段标题", fields, "按钮", "https://example.com")
        assert isinstance(multi_field_card, dict)
        print("[OK] create_multi_field_card() 工作正常")

        return True

    except Exception as e:
        print(f"[ERROR] 测试卡片模板失败: {e}")
        return False


def test_feishu_client_structure():
    """测试飞书客户端结构"""
    print("\n测试飞书客户端结构...")

    try:
        from feishu_client import FeishuClient

        # 检查类方法
        client_methods = ['send_text_message', 'send_card_message', 'get_chat_info']

        for method in client_methods:
            if hasattr(FeishuClient, method):
                print(f"[OK] FeishuClient.{method}() 存在")
            else:
                print(f"[ERROR] FeishuClient.{method}() 不存在")
                return False

        # 注意：这里不实际创建客户端，因为需要有效的凭证
        print("[WARN]  跳过实际客户端创建测试（需要有效凭证）")

        return True

    except Exception as e:
        print(f"[ERROR] 测试飞书客户端结构失败: {e}")
        return False


def main():
    """主测试函数"""
    print("=" * 60)
    print("飞书Demo测试脚本")
    print("=" * 60)

    tests = [
        ("模块导入", test_imports),
        ("依赖包", test_dependencies),
        ("配置结构", test_config_structure),
        ("卡片模板", test_card_templates),
        ("客户端结构", test_feishu_client_structure)
    ]

    results = []

    for test_name, test_func in tests:
        print(f"\n[测试] {test_name}")
        print("-" * 40)

        try:
            success = test_func()
            results.append((test_name, success))

            if success:
                print(f"[OK] {test_name} 通过")
            else:
                print(f"[ERROR] {test_name} 失败")

        except Exception as e:
            print(f"[ERROR] {test_name} 异常: {e}")
            results.append((test_name, False))

    # 汇总结果
    print("\n" + "=" * 60)
    print("测试结果汇总")
    print("=" * 60)

    passed = sum(1 for _, success in results if success)
    total = len(results)

    for test_name, success in results:
        status = "[OK] 通过" if success else "[ERROR] 失败"
        print(f"{test_name:20} {status}")

    print(f"\n总计: {passed}/{total} 个测试通过")

    if passed == total:
        print("\n[SUCCESS] 所有测试通过！Demo程序结构完整。")
        print("\n下一步：")
        print("1. 配置 .env 文件")
        print("2. 运行: uv run python main.py --config")
        print("3. 运行: uv run python main.py --text")
    else:
        print(f"\n[WARN]  有 {total - passed} 个测试失败，请检查问题。")

    return passed == total


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)