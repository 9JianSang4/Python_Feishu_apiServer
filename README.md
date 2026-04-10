# 飞书消息发送演示程序

这是一个使用飞书开放平台API向群组发送消息的Python演示程序。

## 功能特性

- ✅ 发送文本消息到飞书群组
- ✅ 发送卡片消息（支持多种模板）
- ✅ 支持应用凭证和机器人凭证两种模式
- ✅ 获取群组信息
- ✅ 环境变量配置管理
- ✅ 完整的错误处理

## 快速开始

### 1. 安装依赖

```bash
uv sync
```

### 2. 配置飞书应用

1. 访问 [飞书开放平台](https://open.feishu.cn/)
2. 创建企业自建应用或机器人
3. 获取以下信息：
   - **应用凭证**：`App ID` 和 `App Secret`
   - **机器人凭证**：`Bot App ID` 和 `Bot App Secret`（可选）
4. 为应用添加以下权限：
   - `im:message`
   - `im:chat`
5. 发布应用

### 3. 配置环境变量

复制 `.env.example` 文件为 `.env`：

```bash
cp .env.example .env
```

编辑 `.env` 文件，填写你的飞书配置：

```env
# 飞书应用配置（必需）
FEISHU_APP_ID=your_app_id
FEISHU_APP_SECRET=your_app_secret

# 机器人配置（可选，用于机器人模式）
FEISHU_BOT_APP_ID=your_bot_app_id
FEISHU_BOT_APP_SECRET=your_bot_app_secret

# 群组配置（必需）
FEISHU_CHAT_ID=your_chat_id
```

### 4. 获取群组ID

1. 在飞书中打开目标群组
2. 在群组设置中查看群组ID
3. 或者通过API获取

## 使用方法

### 显示帮助信息

```bash
uv run python main.py --help
```

### 显示当前配置

```bash
uv run python main.py --config
```

### 发送文本消息

```bash
uv run python main.py --text
```

### 发送卡片消息

```bash
uv run python main.py --card
```

### 发送通知卡片

```bash
uv run python main.py --notification
```

### 获取群组信息

```bash
uv run python main.py --info
```

### 测试机器人模式

```bash
uv run python main.py --bot
```

### 运行所有演示

```bash
uv run python main.py --all
```

## 项目结构

```
feishu-demo/
├── main.py              # 主程序入口
├── config.py            # 配置管理
├── feishu_client.py     # 飞书客户端
├── card_templates.py    # 卡片消息模板
├── pyproject.toml       # 项目配置和依赖
├── .env.example         # 环境变量示例
└── README.md           # 说明文档
```

## 代码示例

### 发送文本消息

```python
from feishu_client import FeishuClient

client = FeishuClient(use_bot=False)
result = client.send_text_message("chat_id", "Hello, Feishu!")
```

### 发送卡片消息

```python
from feishu_client import FeishuClient
from card_templates import create_simple_card

client = FeishuClient(use_bot=False)
card = create_simple_card("标题", "内容", "按钮", "https://example.com")
result = client.send_card_message("chat_id", card)
```

### 使用机器人模式

```python
from feishu_client import FeishuClient

# 使用机器人凭证
client = FeishuClient(use_bot=True)
result = client.send_text_message("chat_id", "来自机器人的消息")
```

## 注意事项

1. **权限配置**：确保应用有正确的权限
2. **群组ID**：需要正确的群组ID才能发送消息
3. **环境变量**：`.env` 文件不要提交到版本控制
4. **错误处理**：程序包含完整的错误处理，请查看日志输出

## 飞书官方文档

- [飞书开放平台](https://open.feishu.cn/)
- [消息与群组API](https://open.feishu.cn/document/server-docs/im-v1/message/create)
- [卡片消息格式](https://open.feishu.cn/document/ukTMukTMukTM/uczM3QjL3MzN04yNzcDN)

## 许可证

MIT