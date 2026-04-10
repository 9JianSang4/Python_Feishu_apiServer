import json
import logging
from typing import Dict, Any, Optional
from lark_oapi import Client, LogLevel
from lark_oapi.api.im.v1 import *
from config import Config as AppConfig

# 设置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class FeishuClient:
    """飞书客户端"""

    def __init__(self, use_bot: bool = False):
        """
        初始化飞书客户端

        Args:
            use_bot: 是否使用机器人模式（True: 使用机器人凭证，False: 使用应用凭证）
        """
        self.use_bot = use_bot

        if use_bot:
            app_id = AppConfig.BOT_APP_ID
            app_secret = AppConfig.BOT_APP_SECRET
            if not app_id or not app_secret:
                raise ValueError("机器人凭证未配置，请设置 FEISHU_BOT_APP_ID 和 FEISHU_BOT_APP_SECRET")
        else:
            app_id = AppConfig.APP_ID
            app_secret = AppConfig.APP_SECRET
            if not app_id or not app_secret:
                raise ValueError("应用凭证未配置，请设置 FEISHU_APP_ID 和 FEISHU_APP_SECRET")

        # 创建客户端
        self.client = Client.builder() \
            .app_id(app_id) \
            .app_secret(app_secret) \
            .log_level(LogLevel.INFO) \
            .build()

    def send_text_message(self, chat_id: str, content: str) -> Dict[str, Any]:
        """
        发送文本消息到群组

        Args:
            chat_id: 群组ID
            content: 消息内容

        Returns:
            响应数据
        """
        try:
            # 构建请求
            request: CreateMessageRequest = CreateMessageRequest.builder() \
                .receive_id_type("chat_id") \
                .request_body(CreateMessageRequestBody.builder()
                              .receive_id(chat_id)
                              .msg_type("text")
                              .content(json.dumps({"text": content}))
                              .build()) \
                .build()

            # 发送请求
            response: CreateMessageResponse = self.client.im.v1.message.create(request)

            # 处理响应
            if not response.success():
                request_id = response.raw.headers.get('X-Request-Id', response.raw.headers.get('Request-Id', 'unknown'))
                logger.error(f"发送消息失败: {response.msg}, {request_id}")
                return {
                    "success": False,
                    "error": response.msg,
                    "request_id": request_id
                }

            request_id = response.raw.headers.get('X-Request-Id', response.raw.headers.get('Request-Id', 'unknown'))
            logger.info(f"消息发送成功: {response.data.message_id}, 请求ID: {request_id}")
            return {
                "success": True,
                "message_id": response.data.message_id,
                "request_id": request_id
            }

        except Exception as e:
            logger.error(f"发送消息异常: {str(e)}")
            return {
                "success": False,
                "error": str(e)
            }

    def send_card_message(self, chat_id: str, card_content: Dict[str, Any]) -> Dict[str, Any]:
        """
        发送卡片消息到群组

        Args:
            chat_id: 群组ID
            card_content: 卡片内容（JSON格式）

        Returns:
            响应数据
        """
        try:
            # 构建请求
            request: CreateMessageRequest = CreateMessageRequest.builder() \
                .receive_id_type("chat_id") \
                .request_body(CreateMessageRequestBody.builder()
                              .receive_id(chat_id)
                              .msg_type("interactive")
                              .content(json.dumps(card_content))
                              .build()) \
                .build()

            # 发送请求
            response: CreateMessageResponse = self.client.im.v1.message.create(request)

            # 处理响应
            if not response.success():
                request_id = response.raw.headers.get('X-Request-Id', response.raw.headers.get('Request-Id', 'unknown'))
                logger.error(f"发送卡片消息失败: {response.msg}, {request_id}")
                return {
                    "success": False,
                    "error": response.msg,
                    "request_id": request_id
                }

            request_id = response.raw.headers.get('X-Request-Id', response.raw.headers.get('Request-Id', 'unknown'))
            logger.info(f"卡片消息发送成功: {response.data.message_id}, 请求ID: {request_id}")
            return {
                "success": True,
                "message_id": response.data.message_id,
                "request_id": request_id
            }

        except Exception as e:
            logger.error(f"发送卡片消息异常: {str(e)}")
            return {
                "success": False,
                "error": str(e)
            }

    def get_chat_info(self, chat_id: str) -> Dict[str, Any]:
        """
        获取群组信息

        Args:
            chat_id: 群组ID

        Returns:
            群组信息
        """
        try:
            request: GetChatRequest = GetChatRequest.builder() \
                .chat_id(chat_id) \
                .build()

            response: GetChatResponse = self.client.im.v1.chat.get(request)

            if not response.success():
                request_id = response.raw.headers.get('X-Request-Id', response.raw.headers.get('Request-Id', 'unknown'))
                logger.error(f"获取群组信息失败: {response.msg}, {request_id}")
                return {
                    "success": False,
                    "error": response.msg,
                    "request_id": request_id
                }

            request_id = response.raw.headers.get('X-Request-Id', response.raw.headers.get('Request-Id', 'unknown'))
            chat_info = response.data
            return {
                "success": True,
                "chat_id": chat_id,  # 使用传入的chat_id参数
                "name": chat_info.name,
                "description": chat_info.description if hasattr(chat_info, 'description') else '',
                "owner_id": chat_info.owner_id,
                "owner_id_type": chat_info.owner_id_type if hasattr(chat_info, 'owner_id_type') else 'unknown',
                "chat_type": chat_info.chat_type if hasattr(chat_info, 'chat_type') else 'unknown',
                "user_count": chat_info.user_count if hasattr(chat_info, 'user_count') else 0,
                "request_id": request_id
            }

        except Exception as e:
            logger.error(f"获取群组信息异常: {str(e)}")
            return {
                "success": False,
                "error": str(e)
            }