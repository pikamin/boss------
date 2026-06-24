"""
配置文件
"""
import os


class Config:
    """全局配置类"""

    # 输出目录
    OUTPUT_DIR = os.getenv("BOSS_OUTPUT_DIR", "./output")

    # OCR语言设置
    OCR_LANG = os.getenv("BOSS_OCR_LANG", "ch")  # ch=中文, en=英文

    # 是否使用GPU
    USE_GPU = os.getenv("BOSS_USE_GPU", "false").lower() == "true"

    # 默认截图模式
    DEFAULT_MODE = "selection"  # full=全屏, selection=选框

    # 图片保存格式
    IMAGE_FORMAT = "png"

    # JSON缩进
    JSON_INDENT = 4

    # 最小置信度阈值
    MIN_CONFIDENCE = 0.5

    # 是否显示OCR日志
    SHOW_OCR_LOG = False


# 获取配置实例
config = Config()