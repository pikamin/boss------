@echo off
REM Boss直聘视觉解析工具 - 安装脚本

echo ========================================
echo Boss直聘视觉解析工具 - 安装程序
echo ========================================
echo.

REM 检查Python是否安装
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [错误] 未检测到Python，请先安装Python 3.7或更高版本
    echo 下载地址: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo [1/3] 检测到Python环境
python --version
echo.

REM 升级pip
echo [2/3] 升级pip...
python -m pip install --upgrade pip
echo.

REM 安装依赖
echo [3/3] 安装项目依赖...
echo 这可能需要几分钟时间，请耐心等待...
echo.

pip install -r requirements.txt

if %errorlevel% neq 0 (
    echo.
    echo [错误] 依赖安装失败
    echo.
    echo 可能的解决方案:
    echo 1. 使用国内镜像源:
    echo    pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
    echo 2. 单独安装核心库:
    echo    pip install paddlepaddle paddleocr
    echo.
    pause
    exit /b 1
)

echo.
echo ========================================
echo 安装完成！
echo ========================================
echo.
echo 使用方法:
echo   1. 运行测试工具: python test_tool.py
echo   2. 运行主程序:   python main.py
echo   3. 查看帮助:     python main.py --help
echo.
echo 详细文档请查看 README.md
echo.
pause