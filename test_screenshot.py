"""
测试截图功能
"""
import sys
import os

# 设置Qt平台插件路径
base_path = os.path.dirname(os.path.abspath(__file__))
qt_plugin_path = os.path.join(base_path, '.venv', 'Lib', 'site-packages', 'PyQt5', 'Qt5', 'plugins', 'platforms')
if os.path.exists(qt_plugin_path):
    os.environ['QT_QPA_PLATFORM_PLUGIN_PATH'] = qt_plugin_path

from screen_capture import ScreenCapture
import cv2

print("开始测试截图功能...")

# 测试全屏截图
print("\n[测试1] 全屏截图...")
try:
    sc = ScreenCapture()
    img = sc.capture_full_screen()
    print(f"✓ 全屏截图成功，图像尺寸: {img.shape}")
    
    # 保存截图
    output_path = "test_screenshot.png"
    sc.save_image(img, output_path)
    print(f"✓ 截图已保存到: {output_path}")
except Exception as e:
    print(f"✗ 全屏截图失败: {e}")
    import traceback
    traceback.print_exc()

print("\n测试完成！")