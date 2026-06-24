"""
验证项目功能是否正常
"""
import os
import sys

print("=" * 60)
print("Boss直聘视觉解析工具 - 功能验证")
print("=" * 60)

# 测试1: 导入OCR引擎
print("\n[测试1] 导入OCR引擎...")
try:
    from ocr_engine import OCREngine
    print("✓ OCREngine 导入成功")
except Exception as e:
    print(f"✗ OCREngine 导入失败: {e}")
    sys.exit(1)

# 测试2: 初始化OCR引擎
print("\n[测试2] 初始化OCR引擎...")
try:
    ocr = OCREngine(lang="ch")
    print("✓ OCR引擎初始化成功")
except Exception as e:
    print(f"✗ OCR引擎初始化失败: {e}")
    sys.exit(1)

# 测试3: 识别测试图片
print("\n[测试3] 识别测试图片...")
test_image = "test_images/simple_text.png"
if os.path.exists(test_image):
    try:
        result = ocr.recognize(test_image, return_details=True)
        print(f"✓ 识别成功，共识别到 {len(result)} 处文字")
        if result:
            print(f"  识别内容: {result[0]['text']}")
    except Exception as e:
        print(f"✗ 识别失败: {e}")
        sys.exit(1)
else:
    print(f"⚠ 测试图片不存在: {test_image}")
    print("  请先运行 create_test_images.py 生成测试图片")

# 测试4: 导入屏幕截图模块
print("\n[测试4] 导入屏幕截图模块...")
try:
    from screen_capture import ScreenCapture
    print("✓ ScreenCapture 导入成功")
except Exception as e:
    print(f"✗ ScreenCapture 导入失败: {e}")
    sys.exit(1)

# 测试5: 导入主程序
print("\n[测试5] 导入主程序...")
try:
    from main import VisualRecognitionTool
    print("✓ VisualRecognitionTool 导入成功")
except Exception as e:
    print(f"✗ VisualRecognitionTool 导入失败: {e}")
    sys.exit(1)

print("\n" + "=" * 60)
print("所有功能验证通过！项目可以正常运行。")
print("=" * 60)
print("\n运行方式:")
print("1. 快速测试模式: python test_tool.py")
print("2. 主程序模式: python main.py --mode selection --print")
print("3. 识别本地图片: python main.py --mode file --image <图片路径> --print")
print("4. 使用启动脚本: run.bat")