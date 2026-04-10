#!/bin/bash
# 推送到GitHub的脚本

echo "========================================"
echo "推送到GitHub仓库"
echo "========================================"

# 检查是否在正确的目录
if [ ! -d ".git" ]; then
    echo "错误: 当前目录不是Git仓库"
    exit 1
fi

# 检查远程仓库配置
echo "检查远程仓库配置..."
git remote -v

echo ""
echo "========================================"
echo "推送选项:"
echo "1. 使用HTTPS (需要用户名和密码/令牌)"
echo "2. 使用SSH (需要SSH密钥)"
echo "========================================"
echo ""

read -p "请选择推送方式 (1或2): " choice

if [ "$choice" = "1" ]; then
    echo "使用HTTPS方式推送..."
    echo "注意: 如果使用个人访问令牌，密码处输入令牌"
    git push -u origin master
elif [ "$choice" = "2" ]; then
    echo "切换到SSH方式..."
    git remote set-url origin git@github.com:9JianSang4/Python_Feishu_apiServer.git
    git push -u origin master
else
    echo "无效的选择"
fi

echo ""
echo "如果推送失败，请检查:"
echo "1. 网络连接"
echo "2. 认证信息是否正确"
echo "3. 是否有推送权限"