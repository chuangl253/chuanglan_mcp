@echo off
chcp 65001 >nul
echo ========================================
echo 创蓝 253 MCP Server - 安装脚本
echo ========================================
echo.

REM 检查 Python 版本
echo 正在检查 Python 版本...
python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未找到 Python，请先安装 Python 3.10+
    pause
    exit /b 1
)

for /f "tokens=2" %%i in ('python --version 2^>^&1') do set version=%%i
echo 当前 Python 版本：%version%

REM 检查 Python 版本是否 >= 3.10
python -c "import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)" 2>nul
if errorlevel 1 (
    echo.
    echo [警告] Python 版本低于 3.10，请升级 Python
    echo 下载地址：https://www.python.org/downloads/
    pause
    exit /b 1
)

echo.
echo [成功] Python 版本符合要求
echo.

REM 安装依赖
echo 正在安装依赖...
pip install -r requirements.txt
if errorlevel 1 (
    echo [错误] 安装依赖失败
    pause
    exit /b 1
)

echo.
echo [成功] 依赖安装完成
echo.

REM 安装包
echo 正在安装包...
pip install -e .
if errorlevel 1 (
    echo [错误] 安装失败
    pause
    exit /b 1
)

echo.
echo ========================================
echo 安装完成！
echo ========================================
echo.
echo 下一步:
echo 1. 复制 .env.example 为 .env
echo 2. 编辑 .env 填入创蓝账号信息
echo 3. 运行：chuanglan-mcp
echo.
pause
