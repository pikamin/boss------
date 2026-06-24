#!/bin/bash
# Boss直聘视觉解析工具 - 快速启动脚本 (Linux/Mac)

echo "========================================"
echo "Boss直聘视觉解析工具"
echo "========================================"
echo ""

echo "请选择启动模式:"
echo "1. 交互式测试工具 (推荐新手)"
echo "2. 命令行工具 - 选框截图"
echo "3. 命令行工具 - 全屏截图"
echo "4. 生成测试图片"
echo "5. 查看帮助"
echo "6. 退出"
echo ""

read -p "请输入选择 (1-6): " choice

case $choice in
    1)
        echo ""
        echo "启动交互式测试工具..."
        python3 test_tool.py
        ;;
    2)
        echo ""
        echo "启动选框截图模式..."
        echo "提示: 拖动鼠标选择区域，按Enter确认，按ESC取消"
        python3 main.py
        ;;
    3)
        echo ""
        echo "启动全屏截图模式..."
        python3 main.py --mode full --print
        ;;
    4)
        echo ""
        echo "生成测试图片..."
        python3 create_test_images.py
        echo ""
        ;;
    5)
        echo ""
        echo "查看帮助信息..."
        python3 main.py --help
        echo ""
        ;;
    6)
        echo ""
        echo "再见！"
        exit 0
        ;;
    *)
        echo ""
        echo "无效的选择，请重新运行"
        ;;
esac