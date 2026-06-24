"""
Boss直聘视觉解析工具
主程序入口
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
import argparse
import time
from datetime import datetime
from screen_capture import ScreenCapture, capture_full_screen
from ocr_engine import OCREngine, get_ocr_engine


class VisualRecognitionTool:
    """视觉解析识别工具主类"""

    def __init__(self, output_dir="./output", lang="ch", use_gpu=False):
        """
        初始化工具

        Args:
            output_dir: 输出目录
            lang: OCR识别语言
            use_gpu: 是否使用GPU
        """
        self.output_dir = output_dir
        self.lang = lang
        self.use_gpu = use_gpu

        # 创建输出目录
        os.makedirs(output_dir, exist_ok=True)

        # 初始化OCR引擎
        self.ocr_engine = OCREngine(lang=lang, use_gpu=use_gpu)

        # 初始化截图工具
        self.screen_capture = ScreenCapture()

    def capture_and_recognize_full_screen(self, save_screenshot=True):
        """
        全屏截图并识别

        Args:
            save_screenshot: 是否保存截图

        Returns:
            识别结果字典
        """
        print("正在全屏截图...")
        image = self.screen_capture.capture_full_screen()

        if image is None:
            print("截图失败")
            return None

        # 保存截图
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        screenshot_path = os.path.join(self.output_dir, f"screenshot_full_{timestamp}.png")

        if save_screenshot:
            self.screen_capture.save_image(image, screenshot_path)
            print(f"截图已保存: {screenshot_path}")

        # OCR识别
        print("正在进行OCR识别...")
        result = self.ocr_engine.recognize(image, return_details=True)

        # 构建结果
        recognition_result = {
            "timestamp": timestamp,
            "capture_type": "full_screen",
            "screenshot_path": screenshot_path if save_screenshot else None,
            "language": self.lang,
            "total_text_count": len(result),
            "texts": result,
            "full_text": "\n".join([item["text"] for item in result]),
        }

        # 保存JSON结果
        json_path = os.path.join(self.output_dir, f"result_full_{timestamp}.json")
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(recognition_result, f, ensure_ascii=False, indent=4)

        print(f"识别结果已保存: {json_path}")
        print(f"共识别到 {len(result)} 处文字")

        return recognition_result

    def recognize_image_file(self, image_path, save_result=True):
        """
        识别本地图片文件

        Args:
            image_path: 图片文件路径
            save_result: 是否保存识别结果

        Returns:
            识别结果字典
        """
        if not os.path.exists(image_path):
            print(f"文件不存在: {image_path}")
            return None

        print(f"正在识别图片: {image_path}")

        # OCR识别
        result = self.ocr_engine.recognize(image_path, return_details=True)

        # 构建结果
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        recognition_result = {
            "timestamp": timestamp,
            "capture_type": "image_file",
            "image_path": image_path,
            "language": self.lang,
            "total_text_count": len(result),
            "texts": result,
            "full_text": "\n".join([item["text"] for item in result]),
        }

        # 保存JSON结果
        if save_result:
            json_path = os.path.join(self.output_dir, f"result_file_{timestamp}.json")
            with open(json_path, "w", encoding="utf-8") as f:
                json.dump(recognition_result, f, ensure_ascii=False, indent=4)
            print(f"识别结果已保存: {json_path}")

        print(f"共识别到 {len(result)} 处文字")

        return recognition_result

    def print_result(self, result):
        """打印识别结果"""
        if not result:
            return

        print("\n" + "=" * 50)
        print("识别结果")
        print("=" * 50)
        print(f"时间: {result['timestamp']}")
        print(f"类型: {result['capture_type']}")
        print(f"语言: {result['language']}")
        print(f"文字数量: {result['total_text_count']}")
        print("=" * 50)
        print("完整文字:")
        print("-" * 50)
        print(result["full_text"])
        print("-" * 50)
        print("=" * 50)


def main():
    """主函数"""
    parser = argparse.ArgumentParser(description="Boss直聘视觉解析工具")
    parser.add_argument("--mode", "-m", type=str, choices=["full", "file"], default="full", help="截图模式: full=全屏, file=文件")
    parser.add_argument("--image", "-i", type=str, help="图片文件路径（file模式使用）")
    parser.add_argument("--output", "-o", type=str, default="./output", help="输出目录")
    parser.add_argument("--lang", "-l", type=str, default="ch", choices=["ch", "en", "fr", "german", "korean", "japan"], help="OCR识别语言")
    parser.add_argument("--gpu", action="store_true", help="使用GPU加速")
    parser.add_argument("--no-save", action="store_true", help="不保存截图和结果")
    parser.add_argument("--print", "-p", action="store_true", help="打印识别结果到终端")

    args = parser.parse_args()

    # 创建工具实例
    tool = VisualRecognitionTool(output_dir=args.output, lang=args.lang, use_gpu=args.gpu)

    save_files = not args.no_save

    # 根据模式执行
    if args.mode == "full":
        result = tool.capture_and_recognize_full_screen(save_screenshot=save_files)
    elif args.mode == "file":
        if not args.image:
            print("错误: file模式需要指定图片文件路径 (--image)")
            sys.exit(1)
        result = tool.recognize_image_file(args.image, save_result=save_files)
    else:
        print(f"未知的模式: {args.mode}")
        sys.exit(1)

    # 打印结果
    if args.print and result:
        tool.print_result(result)


if __name__ == "__main__":
    main()