@echo off
REM 飞书Demo快速启动脚本（Windows版）

echo =========================================
echo 飞书消息发送Demo - 快速启动
echo =========================================

REM 检查uv是否安装
where uv >nul 2>nul
if errorlevel 1 (
    echo 错误: uv 未安装
    echo 请先安装 uv: https://github.com/astral-sh/uv
    exit /b 1
)

REM 检查Python版本
echo 检查Python版本...
for /f "tokens=1,2 delims=." %%a in ('python -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')"') do (
    set python_major=%%a
    set python_minor=%%b
)
echo 当前Python版本: %python_major%.%python_minor%

if %python_major% LSS 3 (
    echo 警告: 推荐使用 Python 3.11 或更高版本
) else if %python_major% EQU 3 (
    if %python_minor% LSS 11 (
        echo 警告: 推荐使用 Python 3.11 或更高版本
    )
)

REM 安装依赖
echo.
echo 安装依赖...
uv sync

REM 检查环境配置文件
if not exist ".env" (
    echo.
    echo 创建环境配置文件...
    if exist ".env.example" (
        copy .env.example .env >nul
        echo 已创建 .env 文件，请编辑该文件填写你的飞书配置
    ) else (
        echo 错误: .env.example 文件不存在
        exit /b 1
    )
) else (
    echo.
    echo .env 文件已存在
)

REM 运行测试
echo.
echo 运行基本测试...
python test_demo.py
if errorlevel 1 (
    echo 测试失败，请检查问题
    exit /b 1
)
echo 测试通过!

REM 显示使用说明
echo.
echo =========================================
echo 快速使用指南
echo =========================================
echo.
echo 1. 编辑 .env 文件，填写你的飞书配置:
echo    - FEISHU_APP_ID: 应用ID
echo    - FEISHU_APP_SECRET: 应用密钥
echo    - FEISHU_CHAT_ID: 群组ID
echo.
echo 2. 显示当前配置:
echo    uv run python main.py --config
echo.
echo 3. 发送测试消息:
echo    uv run python main.py --text
echo.
echo 4. 查看所有选项:
echo    uv run python main.py --help
echo.
echo 5. 运行示例代码:
echo    python example_usage.py
echo.
echo 详细文档请参考 README.md
echo =========================================

pause