def create_simple_card(title: str, content: str, button_text: str = "查看详情", button_url: str = None) -> dict:
    """
    创建简单卡片消息

    Args:
        title: 卡片标题
        content: 卡片内容
        button_text: 按钮文字
        button_url: 按钮链接

    Returns:
        卡片消息JSON
    """
    card = {
        "config": {
            "wide_screen_mode": True
        },
        "header": {
            "title": {
                "tag": "plain_text",
                "content": title
            },
            "template": "blue"
        },
        "elements": [
            {
                "tag": "div",
                "text": {
                    "tag": "lark_md",
                    "content": content
                }
            }
        ]
    }

    # 添加按钮（如果有链接）
    if button_url:
        card["elements"].append({
            "actions": [
                {
                    "tag": "button",
                    "text": {
                        "tag": "plain_text",
                        "content": button_text
                    },
                    "type": "primary",
                    "url": button_url
                }
            ],
            "tag": "action"
        })

    return card


def create_notification_card(title: str, content: str, level: str = "info") -> dict:
    """
    创建通知卡片

    Args:
        title: 通知标题
        content: 通知内容
        level: 通知级别 (info, success, warning, danger)

    Returns:
        卡片消息JSON
    """
    # 根据级别设置颜色模板
    templates = {
        "info": "blue",
        "success": "green",
        "warning": "orange",
        "danger": "red"
    }

    template = templates.get(level, "blue")

    return {
        "config": {
            "wide_screen_mode": True
        },
        "header": {
            "title": {
                "tag": "plain_text",
                "content": title
            },
            "template": template
        },
        "elements": [
            {
                "tag": "div",
                "text": {
                    "tag": "lark_md",
                    "content": content
                }
            }
        ]
    }


def create_multi_field_card(title: str, fields: list, button_text: str = None, button_url: str = None) -> dict:
    """
    创建多字段卡片

    Args:
        title: 卡片标题
        fields: 字段列表，每个字段为 (字段名, 字段值) 元组
        button_text: 按钮文字
        button_url: 按钮链接

    Returns:
        卡片消息JSON
    """
    elements = []

    # 添加字段
    for field_name, field_value in fields:
        elements.append({
            "fields": [
                {
                    "is_short": True,
                    "text": {
                        "tag": "lark_md",
                        "content": f"**{field_name}**"
                    }
                },
                {
                    "is_short": True,
                    "text": {
                        "tag": "lark_md",
                        "content": field_value
                    }
                }
            ],
            "tag": "div"
        })

    card = {
        "config": {
            "wide_screen_mode": True
        },
        "header": {
            "title": {
                "tag": "plain_text",
                "content": title
            },
            "template": "blue"
        },
        "elements": elements
    }

    # 添加按钮（如果有）
    if button_text and button_url:
        card["elements"].append({
            "actions": [
                {
                    "tag": "button",
                    "text": {
                        "tag": "plain_text",
                        "content": button_text
                    },
                    "type": "primary",
                    "url": button_url
                }
            ],
            "tag": "action"
        })

    return card