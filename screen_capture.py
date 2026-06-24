"""
屏幕截图模块
提供屏幕截图功能，支持全屏截图
"""
import sys
import cv2
import numpy as np
from PyQt5.QtWidgets import QApplication
from PyQt5.QtGui import QPixmap, QImage


class ScreenCapture:
    """屏幕截图类，支持全屏截图"""

    def __init__(self):
        self.app = None

    def capture_full_screen(self):
        """全屏截图"""
        from PyQt5.QtWidgets import QApplication
        from PyQt5.QtGui import QImage
        
        # 确保 QApplication 已初始化
        if not self.app:
            self.app = QApplication.instance()
            if not self.app:
                self.app = QApplication(sys.argv)
        
        # 使用 PyQt5 的屏幕截图功能
        screen = QApplication.primaryScreen()
        pixmap = screen.grabWindow(0)  # 0 表示整个屏幕
        
        # 将 QPixmap 转换为 OpenCV 格式
        qimage = pixmap.toImage()
        width = qimage.width()
        height = qimage.height()
        
        # 转换为 RGB 格式
        if qimage.format() != QImage.Format_RGB888:
            qimage = qimage.convertToFormat(QImage.Format_RGB888)
        
        # 获取像素数据
        ptr = qimage.bits()
        ptr.setsize(qimage.byteCount())
        img_array = np.array(ptr).reshape(height, width, 3)
        
        return img_array

    def save_image(self, image, filepath):
        """保存图片到文件"""
        cv2.imwrite(filepath, cv2.cvtColor(image, cv2.COLOR_RGB2BGR))


def capture_full_screen():
    """全屏截图的便捷函数"""
    capture = ScreenCapture()
    return capture.capture_full_screen()