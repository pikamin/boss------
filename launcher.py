"""
Boss直聘视觉解析工具 - 图形化启动器
解决 VS Code 终端无法交互式输入的问题
"""
import os
import sys
import tkinter as tk
from tkinter import messagebox, filedialog

# 设置Qt平台插件路径
base_path = os.path.dirname(os.path.abspath(__file__))
qt_plugin_path = os.path.join(base_path, '.venv', 'Lib', 'site-packages', 'PyQt5', 'Qt5', 'plugins', 'platforms')
if os.path.exists(qt_plugin_path):
    os.environ['QT_QPA_PLATFORM_PLUGIN_PATH'] = qt_plugin_path

def run_quick_test():
    """运行快速测试模式"""
    os.system(f'"{sys.executable}" test_tool.py')

def run_full_screen_mode():
    """运行全屏截图模式"""
    os.system(f'"{sys.executable}" main.py --mode full --print')

def run_file_mode():
    """运行文件识别模式"""
    file_path = filedialog.askopenfilename(
        title="选择图片文件",
        filetypes=[
            ("图片文件", "*.png *.jpg *.jpeg *.bmp"),
            ("所有文件", "*.*")
        ]
    )
    if file_path:
        os.system(f'"{sys.executable}" main.py --mode file --image "{file_path}" --print')

def run_verify():
    """运行功能验证"""
    os.system(f'"{sys.executable}" verify.py')

def create_launcher():
    """创建图形化启动器"""
    root = tk.Tk()
    root.title("Boss直聘视觉解析工具 - 启动器")
    root.geometry("500x400")
    root.resizable(False, False)
    
    # 设置窗口居中
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f'{width}x{height}+{x}+{y}')
    
    # 标题
    title_label = tk.Label(
        root,
        text="Boss直聘视觉解析工具",
        font=("Microsoft YaHei", 16, "bold"),
        fg="#2c3e50"
    )
    title_label.pack(pady=20)
    
    subtitle_label = tk.Label(
        root,
        text="请选择运行模式",
        font=("Microsoft YaHei", 10),
        fg="#7f8c8d"
    )
    subtitle_label.pack(pady=5)
    
    # 分隔线
    separator = tk.Frame(root, height=2, bg="#bdc3c7")
    separator.pack(fill="x", padx=20, pady=15)
    
    # 按钮容器
    button_frame = tk.Frame(root)
    button_frame.pack(pady=10, padx=20, fill="x")
    
    # 按钮样式
    button_config = {
        "font": ("Microsoft YaHei", 10),
        "width": 35,
        "height": 2,
        "bg": "#3498db",
        "fg": "white",
        "activebackground": "#2980b9",
        "activeforeground": "white",
        "relief": "raised",
        "bd": 3
    }
    
    # 功能按钮
    btn1 = tk.Button(
        button_frame,
        text="🚀 快速测试模式 (test_tool.py)",
        command=run_quick_test,
        **button_config
    )
    btn1.pack(pady=5)
    
    btn3 = tk.Button(
        button_frame,
        text="🖥️ 全屏截图识别 (full)",
        command=run_full_screen_mode,
        **button_config
    )
    btn3.pack(pady=5)
    
    btn4 = tk.Button(
        button_frame,
        text="📁 识别本地图片 (file)",
        command=run_file_mode,
        **button_config
    )
    btn4.pack(pady=5)
    
    # 分隔线
    separator2 = tk.Frame(root, height=2, bg="#bdc3c7")
    separator2.pack(fill="x", padx=20, pady=15)
    
    # 验证按钮
    btn_verify = tk.Button(
        root,
        text="✅ 功能验证",
        command=run_verify,
        font=("Microsoft YaHei", 10),
        width=35,
        height=2,
        bg="#27ae60",
        fg="white",
        activebackground="#229954"
    )
    btn_verify.pack(pady=5)
    
    # 说明文字
    info_label = tk.Label(
        root,
        text="提示：截图功能需要鼠标交互，请在弹出的窗口中操作",
        font=("Microsoft YaHei", 8),
        fg="#95a5a6"
    )
    info_label.pack(pady=10)
    
    root.mainloop()

if __name__ == "__main__":
    create_launcher()