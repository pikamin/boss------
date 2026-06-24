"""
OCR识别引擎模块
使用RapidOCR进行文字识别（基于ONNXRuntime，更稳定且无需PaddlePaddle）
"""
import json
import os
from typing import List, Dict, Any, Optional
from rapidocr_onnxruntime import RapidOCR


class OCREngine:
    """OCR识别引擎类"""

    def __init__(
        self,
        use_angle_cls=True,
        lang="ch",
        det_model_dir=None,
        rec_model_dir=None,
        cls_model_dir=None,
        use_gpu=False,
    ):
        """
        初始化OCR引擎

        Args:
            use_angle_cls: 是否使用方向分类器（兼容旧参数，已废弃）
            lang: 语言，支持 ch(中文), en(英文)
            det_model_dir: 检测模型路径（兼容旧参数，已废弃）
            rec_model_dir: 识别模型路径（兼容旧参数，已废弃）
            cls_model_dir: 方向分类器模型路径（兼容旧参数，已废弃）
            use_gpu: 是否使用GPU（兼容旧参数，已废弃）
        """
        # 使用RapidOCR，基于ONNXRuntime，更稳定
        self.ocr = RapidOCR()
        self.lang = lang

    def recognize(self, image, return_details=True):
        """
        识别图片中的文字

        Args:
            image: 图片，可以是文件路径、numpy数组或PIL Image对象
            return_details: 是否返回详细信息（位置、置信度等）

        Returns:
            如果return_details为True，返回详细结果的列表
            如果return_details为False，返回识别到的文字列表
        """
        # 处理不同类型的输入
        if isinstance(image, str):
            # 文件路径
            if not os.path.exists(image):
                raise FileNotFoundError(f"文件不存在: {image}")
            result, elapse = self.ocr(image)
        else:
            # numpy数组或PIL Image
            result, elapse = self.ocr(image)

        if not result:
            if return_details:
                return []
            else:
                return []

        if return_details:
            # 返回详细信息
            formatted_result = []
            for item in result:
                box = item[0]  # 文字框坐标 [[x1,y1],[x2,y2],[x3,y3],[x4,y4]]
                text = item[1]  # 文字内容
                confidence = item[2]  # 置信度

                formatted_item = {
                    "text": text,
                    "confidence": round(confidence, 4),
                    "box": [[int(point[0]), int(point[1])] for point in box],
                    "bbox": self._get_bbox(box),
                }
                formatted_result.append(formatted_item)

            return formatted_result
        else:
            # 只返回文字
            return [item[1] for item in result]

    def _get_bbox(self, box):
        """从四点坐标获取边界框"""
        x_coords = [point[0] for point in box]
        y_coords = [point[1] for point in box]
        return {
            "x_min": int(min(x_coords)),
            "y_min": int(min(y_coords)),
            "x_max": int(max(x_coords)),
            "y_max": int(max(y_coords)),
            "width": int(max(x_coords) - min(x_coords)),
            "height": int(max(y_coords) - min(y_coords)),
        }

    def recognize_to_json(self, image, output_path=None, pretty=True):
        """
        识别图片中的文字并输出为JSON格式

        Args:
            image: 图片
            output_path: JSON输出文件路径，如果为None则返回JSON字符串
            pretty: 是否格式化JSON

        Returns:
            如果output_path为None，返回JSON字符串
            否则返回None，将结果保存到文件
        """
        result = {
            "language": self.lang,
            "total_text_count": 0,
            "texts": [],
        }

        recognition_result = self.recognize(image, return_details=True)

        result["texts"] = recognition_result
        result["total_text_count"] = len(recognition_result)

        # 添加完整文本（合并所有识别结果）
        full_text = "\n".join([item["text"] for item in recognition_result])
        result["full_text"] = full_text

        json_str = json.dumps(result, ensure_ascii=False, indent=4 if pretty else None)

        if output_path:
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(json_str)
            return None
        else:
            return json_str

    def extract_structured_data(self, image, pattern=None):
        """
        从图片中提取结构化数据

        Args:
            image: 图片
            pattern: 可选的正则表达式模式，用于过滤识别结果

        Returns:
            结构化数据字典
        """
        recognition_result = self.recognize(image, return_details=True)

        structured_data = {
            "language": self.lang,
            "raw_texts": [item["text"] for item in recognition_result],
            "texts_with_details": recognition_result,
        }

        # 按位置排序（从上到下，从左到右）
        sorted_texts = sorted(recognition_result, key=lambda x: (x["bbox"]["y_min"], x["bbox"]["x_min"]))
        structured_data["sorted_texts"] = [item["text"] for item in sorted_texts]

        # 如果提供了模式，进行过滤
        if pattern:
            import re

            filtered_texts = []
            for item in recognition_result:
                if re.search(pattern, item["text"]):
                    filtered_texts.append(item)
            structured_data["filtered_texts"] = filtered_texts

        return structured_data


def create_ocr_engine(lang="ch", use_gpu=False):
    """创建OCR引擎的便捷函数"""
    return OCREngine(lang=lang, use_gpu=use_gpu)


# 预定义的OCR引擎实例（延迟加载）
_ocr_engine = None


def get_ocr_engine(lang="ch", use_gpu=False):
    """获取全局OCR引擎实例（单例模式）"""
    global _ocr_engine
    if _ocr_engine is None:
        _ocr_engine = OCREngine(lang=lang, use_gpu=use_gpu)
    return _ocr_engine