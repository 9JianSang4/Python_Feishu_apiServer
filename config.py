import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

class Config:
    """飞书配置类"""

    # 应用凭证
    APP_ID = os.getenv("FEISHU_APP_ID")
    APP_SECRET = os.getenv("FEISHU_APP_SECRET")

    # 机器人凭证（如果使用机器人）
    BOT_APP_ID = os.getenv("FEISHU_BOT_APP_ID")
    BOT_APP_SECRET = os.getenv("FEISHU_BOT_APP_SECRET")

    # 群组ID
    CHAT_ID = os.getenv("FEISHU_CHAT_ID")

    @classmethod
    def validate(cls):
        """验证配置是否完整"""
        missing = []

        # 检查应用凭证或机器人凭证
        if not cls.APP_ID and not cls.BOT_APP_ID:
            missing.append("FEISHU_APP_ID 或 FEISHU_BOT_APP_ID")
        if not cls.APP_SECRET and not cls.BOT_APP_SECRET:
            missing.append("FEISHU_APP_SECRET 或 FEISHU_BOT_APP_SECRET")

        if not cls.CHAT_ID:
            missing.append("FEISHU_CHAT_ID")

        if missing:
            raise ValueError(f"缺少必要的环境变量: {', '.join(missing)}")

        return True