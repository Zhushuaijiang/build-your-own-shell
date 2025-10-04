@echo off
chcp 65001 >nul
echo GitHub仓库自动下载器
echo ====================

REM 检查Python是否安装
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误: 未找到Python，请先安装Python 3.6+
    pause
    exit /b 1
)

REM 检查Git是否安装
git --version >nul 2>&1
if errorlevel 1 (
    echo 错误: 未找到Git，请先安装Git
    pause
    exit /b 1
)

REM 检查README.md是否存在
if not exist "README.md" (
    echo 错误: 未找到README.md文件
    pause
    exit /b 1
)

echo 开始下载GitHub仓库...
echo.

REM 运行Python脚本
python github_repo_downloader.py

echo.
echo 下载完成！
pause

