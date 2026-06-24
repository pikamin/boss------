#!/bin/bash
# Boss直聘视觉解析工具 - 安装脚本 (Linux/Mac)

echo "========================================"
echo "Boss直聘视觉解析工具 - 安装程序"
echo "========================================"
echo ""

# 检查Python是否安装
if ! command -v python3 &> /dev/null; then
    echo "[错误] 未检测到Python3，请先安装Python 3.7或更高版本"
    echo "Ubuntu/Debian: sudo apt-get install python3 python3-pip"
    echo "macOS: brew install python3"
    exit 1
fi

echo "[1/3] 检测到Python环境"
python3 --version
echo ""

# 升级pip
echo "[2/3] 升级pip..."
python3 -m pip install --upgrade pip
echo ""

# 安装依赖
echo "[3/3] 安装项目依赖..."
echo "这可能需要几分钟时间，请耐心等待..."
echo ""

pip3 install -r requirements.txt

if [ $? -ne 0 ]; then
    echo ""
    echo "[错误] 依赖安装失败"
    echo ""
    echo "可能的解决方案:"
    echo "1. 使用国内镜像源:"
    echo "   pip3 install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple"
    echo "2. 单独安装核心库:"
    echo "   pip3 install paddlepaddle paddleocr"
    echo ""
    exit 1
fi

echo ""
echo "========================================"
echo "安装完成！"
echo "========================================"
echo ""
echo "使用方法:"
echo "  1. 运行测试工具: python3 test_tool.py"
echo "  2. 运行主程序:   python3 main.py"
echo "  3. 查看帮助:     python3 main.py --help"
echo ""
echo "详细文档请查看 README.md"
echo ""