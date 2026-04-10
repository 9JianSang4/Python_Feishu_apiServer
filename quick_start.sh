#!/bin/bash
# 飞书Demo快速启动脚本

set -e

echo "========================================="
echo "飞书消息发送Demo - 快速启动"
echo "========================================="

# 检查uv是否安装
if ! command -v uv &> /dev/null; then
    echo "错误: uv 未安装"
    echo "请先安装 uv: https://github.com/astral-sh/uv"
    exit 1
fi

# 检查Python版本
echo "检查Python版本..."
python_version=$(python -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')")
echo "当前Python版本: $python_version"

if [[ $(echo "$python_version < 3.11" | bc) -eq 1 ]]; then
    echo "警告: 推荐使用 Python 3.11 或更高版本"
fi

# 安装依赖
echo -e "\n安装依赖..."
uv sync

# 检查环境配置文件
if [ ! -f ".env" ]; then
    echo -e "\n创建环境配置文件..."
    if [ -f ".env.example" ]; then
        cp .env.example .env
        echo "已创建 .env 文件，请编辑该文件填写你的飞书配置"
    else
        echo "错误: .env.example 文件不存在"
        exit 1
    fi
else
    echo -e "\n.env 文件已存在"
fi

# 运行测试
echo -e "\n运行基本测试..."
if python test_demo.py; then
    echo "测试通过!"
else
    echo "测试失败，请检查问题"
    exit 1
fi

# 显示使用说明
echo -e "\n========================================="
echo "快速使用指南"
echo "========================================="
echo ""
echo "1. 编辑 .env 文件，填写你的飞书配置:"
echo "   - FEISHU_APP_ID: 应用ID"
echo "   - FEISHU_APP_SECRET: 应用密钥"
echo "   - FEISHU_CHAT_ID: 群组ID"
echo ""
echo "2. 显示当前配置:"
echo "   uv run python main.py --config"
echo ""
echo "3. 发送测试消息:"
echo "   uv run python main.py --text"
echo ""
echo "4. 查看所有选项:"
echo "   uv run python main.py --help"
echo ""
echo "5. 运行示例代码:"
echo "   python example_usage.py"
echo ""
echo "详细文档请参考 README.md"
echo "========================================="