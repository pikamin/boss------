"""
快速测试脚本
演示工具的基本功能
"""
import os
import sys

# 设置Qt平台插件路径
if getattr(sys, 'frozen', False):
    # 如果是打包后的可执行文件
    base_path = os.path.dirname(sys.executable)
else:
    # 如果是Python脚本
    base_path = os.path.dirname(os.path.abspath(__file__))

qt_plugin_path = os.path.join(base_path, '.venv', 'Lib', 'site-packages', 'PyQt5', 'Qt5', 'plugins', 'platforms')
if os.path.exists(qt_plugin_path):
    os.environ['QT_QPA_PLATFORM_PLUGIN_PATH'] = qt_plugin_path

import json
from screen_capture import ScreenCapture, capture_full_screen
from ocr_engine import OCREngine


def quick_test():
    """快速测试全屏截图和OCR识别"""
    print("=" * 60)
    print("Boss直聘视觉解析工具 - 快速测试")
    print("=" * 60)
    print("\n请选择测试模式:")
    print("1. 全屏截图识别")
    print("2. 识别本地图片")

    choice = input("\n请输入选择 (1/2): ").strip()

    # 初始化OCR引擎
    print("\n正在初始化OCR引擎...")
    ocr = OCREngine(lang="ch")
    print("OCR引擎初始化完成！")

    image = None
    mode = ""

    if choice == "1":
        mode = "full"
        print("\n" + "=" * 60)
        print("全屏截图模式")
        print("=" * 60)
        input("按 Enter 开始截图...")

        image = capture_full_screen()

    elif choice == "2":
        mode = "file"
        image_path = input("\n请输入图片文件路径: ").strip()

        if not os.path.exists(image_path):
            print(f"错误: 文件不存在 - {image_path}")
            return

        # 直接识别文件
        print("\n正在识别...")
        result = ocr.recognize(image_path, return_details=True)

        print("\n" + "=" * 60)
        print("识别结果")
        print("=" * 60)
        print(f"共识别到 {len(result)} 处文字")
        print("=" * 60)

        for i, item in enumerate(result, 1):
            print(f"\n[{i}] {item['text']}")
            print(f"    置信度: {item['confidence']:.2%}")
            print(f"    位置: {item['bbox']}")

        print("\n完整文字:")
        print("-" * 60)
        full_text = "\n".join([item['text'] for item in result])
        print(full_text)
        print("-" * 60)

        # 保存JSON
        save = input("\n是否保存为JSON文件? (y/n): ").strip().lower()
        if save == 'y':
            output_path = input("请输入保存路径 (默认: output.json): ").strip() or "output.json"
            os.makedirs(os.path.dirname(output_path) if os.path.dirname(output_path) else ".", exist_ok=True)

            json_data = {
                "mode": mode,
                "total_text_count": len(result),
                "texts": result,
                "full_text": full_text
            }

            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(json_data, f, ensure_ascii=False, indent=4)
            print(f"结果已保存到: {output_path}")

        return

    else:
        print("无效的选择")
        return

    # 处理截图识别
    if image is not None:
        print("\n正在进行OCR识别...")
        result = ocr.recognize(image, return_details=True)

        print("\n" + "=" * 60)
        print("识别结果")
        print("=" * 60)
        print(f"截图模式: {mode}")
        print(f"共识别到 {len(result)} 处文字")
        print("=" * 60)

        for i, item in enumerate(result, 1):
            print(f"\n[{i}] {item['text']}")
            print(f"    置信度: {item['confidence']:.2%}")
            print(f"    位置: {item['bbox']}")

        print("\n完整文字:")
        print("-" * 60)
        full_text = "\n".join([item['text'] for item in result])
        print(full_text)
        print("-" * 60)

        # 保存选项
        print("\n保存选项:")
        print("1. 保存为JSON文件")
        print("2. 保存截图")
        print("3. 全部保存")
        print("4. 不保存")

        save_choice = input("请选择 (1/2/3/4): ").strip()

        from screen_capture import ScreenCapture
        capture = ScreenCapture()

        if save_choice in ["1", "3"]:
            import datetime
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")

            json_data = {
                "timestamp": timestamp,
                "mode": mode,
                "total_text_count": len(result),
                "texts": result,
                "full_text": full_text
            }

            json_path = f"result_{timestamp}.json"
            with open(json_path, 'w', encoding='utf-8') as f:
                json.dump(json_data, f, ensure_ascii=False, indent=4)
            print(f"JSON已保存到: {json_path}")

        if save_choice in ["2", "3"]:
            import datetime
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            img_path = f"screenshot_{timestamp}.png"
            capture.save_image(image, img_path)
            print(f"截图已保存到: {img_path}")

    else:
        print("截图已取消")


def interactive_mode():
    """交互式模式"""
    print("\n" + "=" * 60)
    print("Boss直聘视觉解析工具 - 交互式模式")
    print("=" * 60)

    ocr = OCREngine(lang="ch")
    capture = ScreenCapture()

    while True:
        print("\n可用操作:")
        print("1. 全屏截图识别")
        print("2. 识别本地图片")
        print("3. 切换语言 (当前: 中文)")
        print("4. 退出")

        choice = input("\n请选择操作 (1-4): ").strip()

        if choice == "1":
            image = capture_full_screen()
            if image is not None:
                result = ocr.recognize(image, return_details=True)
                print_result(result)

        elif choice == "2":
            path = input("请输入图片路径: ").strip()
            if os.path.exists(path):
                result = ocr.recognize(path, return_details=True)
                print_result(result)
            else:
                print("文件不存在")

        elif choice == "3":
            print("可选语言: ch(中文), en(英文), japan(日文), korean(韩文)")
            lang = input("请输入语言代码: ").strip()
            if lang in ["ch", "en", "japan", "korean"]:
                ocr = OCREngine(lang=lang)
                print(f"已切换到: {lang}")
            else:
                print("无效的语言代码")

        elif choice == "4":
            print("再见！")
            break

        else:
            print("无效的选择")


def print_result(result):
    """打印识别结果"""
    print("\n" + "=" * 60)
    print("识别结果")
    print("=" * 60)
    print(f"共识别到 {len(result)} 处文字")
    print("=" * 60)

    for i, item in enumerate(result, 1):
        print(f"\n[{i}] {item['text']}")
        print(f"    置信度: {item['confidence']:.2%}")

    print("\n完整文字:")
    print("-" * 60)
    print("\n".join([item['text'] for item in result]))
    print("-" * 60)


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == "--interactive":
        interactive_mode()
    else:
        quick_test()