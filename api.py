"""
Boss直聘视觉解析工具 - API接口
提供简洁的编程接口供其他程序调用
"""
import os
import json
from typing import Optional, List, Dict, Any, Union
from screen_capture import ScreenCapture, capture_selection, capture_full_screen
from ocr_engine import OCREngine, get_ocr_engine


class BossVisionParser:
    """
    Boss直聘视觉解析工具API类

    提供简洁的接口进行屏幕截图和OCR识别
    """

    _instance = None
    _ocr_engine = None

    def __new__(cls, *args, **kwargs):
        """单例模式"""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(
        self,
        lang: str = "ch",
        use_gpu: bool = False,
        output_dir: str = "./output",
    ):
        """
        初始化视觉解析工具

        Args:
            lang: OCR识别语言，默认中文
            use_gpu: 是否使用GPU加速
            output_dir: 输出目录
        """
        self.lang = lang
        self.use_gpu = use_gpu
        self.output_dir = output_dir

        # 创建输出目录
        os.makedirs(output_dir, exist_ok=True)

        # 初始化OCR引擎（延迟加载）
        self._ocr_engine = None

        # 初始化截图工具
        self._screen_capture = None

    @property
    def ocr_engine(self) -> OCREngine:
        """获取OCR引擎实例（懒加载）"""
        if self._ocr_engine is None:
            self._ocr_engine = OCREngine(lang=self.lang, use_gpu=self.use_gpu)
        return self._ocr_engine

    @property
    def screen_capture(self) -> ScreenCapture:
        """获取截图工具实例（懒加载）"""
        if self._screen_capture is None:
            self._screen_capture = ScreenCapture()
        return self._screen_capture

    def capture_selection(
        self,
        save: bool = True,
        return_image: bool = False,
    ) -> Union[Dict[str, Any], None]:
        """
        选框截图并识别

        Args:
            save: 是否保存截图和结果
            return_image: 是否同时返回图片数据

        Returns:
            识别结果字典，包含texts, full_text等信息
        """
        import datetime

        # 截图
        image = self.screen_capture.capture_selection()
        if image is None:
            return None

        # OCR识别
        result = self.ocr_engine.recognize(image, return_details=True)

        # 构建返回结果
        response = {
            "success": True,
            "mode": "selection",
            "texts": result,
            "full_text": "\n".join([item["text"] for item in result]),
            "count": len(result),
        }

        # 保存文件
        if save:
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")

            # 保存截图
            img_path = os.path.join(self.output_dir, f"selection_{timestamp}.png")
            self.screen_capture.save_image(image, img_path)

            # 保存JSON结果
            json_path = os.path.join(self.output_dir, f"result_selection_{timestamp}.json")
            with open(json_path, "w", encoding="utf-8") as f:
                json.dump(response, f, ensure_ascii=False, indent=4)

            response["screenshot_path"] = img_path
            response["result_path"] = json_path

        # 返回图片数据
        if return_image:
            response["image"] = image

        return response

    def capture_full_screen(
        self,
        save: bool = True,
        return_image: bool = False,
    ) -> Union[Dict[str, Any], None]:
        """
        全屏截图并识别

        Args:
            save: 是否保存截图和结果
            return_image: 是否同时返回图片数据

        Returns:
            识别结果字典
        """
        import datetime

        # 截图
        image = self.screen_capture.capture_full_screen()
        if image is None:
            return None

        # OCR识别
        result = self.ocr_engine.recognize(image, return_details=True)

        # 构建返回结果
        response = {
            "success": True,
            "mode": "full_screen",
            "texts": result,
            "full_text": "\n".join([item["text"] for item in result]),
            "count": len(result),
        }

        # 保存文件
        if save:
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")

            # 保存截图
            img_path = os.path.join(self.output_dir, f"fullscreen_{timestamp}.png")
            self.screen_capture.save_image(image, img_path)

            # 保存JSON结果
            json_path = os.path.join(self.output_dir, f"result_fullscreen_{timestamp}.json")
            with open(json_path, "w", encoding="utf-8") as f:
                json.dump(response, f, ensure_ascii=False, indent=4)

            response["screenshot_path"] = img_path
            response["result_path"] = json_path

        # 返回图片数据
        if return_image:
            response["image"] = image

        return response

    def recognize_file(
        self,
        image_path: str,
        save: bool = True,
    ) -> Union[Dict[str, Any], None]:
        """
        识别本地图片文件

        Args:
            image_path: 图片文件路径
            save: 是否保存识别结果

        Returns:
            识别结果字典
        """
        if not os.path.exists(image_path):
            return {
                "success": False,
                "error": f"文件不存在: {image_path}",
            }

        # OCR识别
        result = self.ocr_engine.recognize(image_path, return_details=True)

        # 构建返回结果
        response = {
            "success": True,
            "mode": "file",
            "image_path": image_path,
            "texts": result,
            "full_text": "\n".join([item["text"] for item in result]),
            "count": len(result),
        }

        # 保存文件
        if save:
            import datetime

            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            json_path = os.path.join(self.output_dir, f"result_file_{timestamp}.json")

            with open(json_path, "w", encoding="utf-8") as f:
                json.dump(response, f, ensure_ascii=False, indent=4)

            response["result_path"] = json_path

        return response

    def recognize_image(self, image, return_details: bool = True) -> List[Dict[str, Any]]:
        """
        识别图片（numpy数组或PIL Image）

        Args:
            image: 图片数据
            return_details: 是否返回详细信息

        Returns:
            识别结果列表
        """
        return self.ocr_engine.recognize(image, return_details=return_details)

    def get_texts_only(self, image) -> List[str]:
        """
        只获取识别到的文字（不含位置等信息）

        Args:
            image: 图片数据

        Returns:
            文字列表
        """
        return self.ocr_engine.recognize(image, return_details=False)

    def extract_keywords(
        self,
        image,
        keywords: List[str],
        case_sensitive: bool = False,
    ) -> Dict[str, List[Dict[str, Any]]]:
        """
        提取包含指定关键词的文字块

        Args:
            image: 图片数据
            keywords: 关键词列表
            case_sensitive: 是否区分大小写

        Returns:
            按关键词分组的识别结果
        """
        result = self.ocr_engine.recognize(image, return_details=True)

        keyword_results = {keyword: [] for keyword in keywords}

        for item in result:
            text = item["text"]
            search_text = text if case_sensitive else text.lower()

            for keyword in keywords:
                search_keyword = keyword if case_sensitive else keyword.lower()
                if search_keyword in search_text:
                    keyword_results[keyword].append(item)

        return keyword_results


# 便捷函数
def quick_selection(lang: str = "ch") -> Dict[str, Any]:
    """快速选框截图并识别"""
    parser = BossVisionParser(lang=lang)
    return parser.capture_selection(save=False)


def quick_fullscreen(lang: str = "ch") -> Dict[str, Any]:
    """快速全屏截图并识别"""
    parser = BossVisionParser(lang=lang)
    return parser.capture_full_screen(save=False)


def quick_recognize(image_path: str, lang: str = "ch") -> Dict[str, Any]:
    """快速识别图片文件"""
    parser = BossVisionParser(lang=lang)
    return parser.recognize_file(image_path, save=False)


# 示例用法
if __name__ == "__main__":
    # 示例1: 创建解析器实例
    parser = BossVisionParser(lang="ch")

    # 示例2: 选框截图识别
    print("示例: 选框截图识别")
    result = parser.capture_selection(save=False)
    if result:
        print(f"识别到 {result['count']} 处文字")
        print(result['full_text'])

    # 示例3: 提取关键词
    # parser = BossVisionParser(lang="ch")
    # result = parser.capture_selection(save=False)
    # if result:
    #     keywords = parser.extract_keywords(result['image'], ['薪资', '职位', '经验'])
    #     print(keywords)