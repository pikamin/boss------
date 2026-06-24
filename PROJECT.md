# Boss直聘视觉解析工具

一个功能完整的Python视觉解析识别工具，专为Boss直聘等招聘平台设计。

## 📋 项目概述

本项目提供了一套完整的视觉解析解决方案，包含：
- ✅ **屏幕截图**：支持全屏和选框截图
- ✅ **OCR识别**：基于PaddleOCR的高精度文字识别
- ✅ **JSON输出**：结构化的识别结果
- ✅ **多语言支持**：中文、英文、日文、韩文等
- ✅ **API接口**：方便集成到其他项目

## 🚀 快速开始

### 1. 安装依赖

**Windows:**
```bash
install.bat
```

**Linux/Mac:**
```bash
chmod +x install.sh
./install.sh
```

**手动安装:**
```bash
pip install -r requirements.txt
```

### 2. 运行工具

```bash
# 方式1: 交互式测试（推荐新手）
python test_tool.py

# 方式2: 命令行使用
python main.py

# 方式3: 查看帮助
python main.py --help
```

## 📁 项目结构

```
boss直聘视觉解析/
├── main.py              # 主程序入口（命令行工具）
├── api.py               # Python API接口
├── screen_capture.py    # 屏幕截图模块
├── ocr_engine.py        # OCR识别引擎
├── config.py            # 配置文件
├── test_tool.py         # 交互式测试工具
├── requirements.txt     # 依赖列表
├── install.bat          # Windows安装脚本
├── install.sh           # Linux/Mac安装脚本
├── README.md            # 项目说明文档
├── EXAMPLES.md          # 详细使用示例
└── .gitignore          # Git忽略配置
```

## 💡 使用方式

### 命令行使用

```bash
# 选框截图识别
python main.py

# 全屏截图识别
python main.py --mode full

# 识别本地图片
python main.py --mode file --image test.png

# 打印结果到终端
python main.py --print

# 使用GPU加速
python main.py --gpu

# 指定语言
python main.py --lang en
```

### Python API使用

```python
from api import BossVisionParser

# 创建解析器
parser = BossVisionParser(lang="ch")

# 选框截图识别
result = parser.capture_selection()

if result:
    print(result['full_text'])
    print(f"识别到 {result['count']} 处文字")
```

### 快速函数调用

```python
from api import quick_selection

# 一行代码完成选框截图和OCR
result = quick_selection()
print(result['full_text'])
```

## 📊 输出格式

### JSON结果示例

```json
{
    "success": true,
    "mode": "selection",
    "texts": [
        {
            "text": "识别到的文字",
            "confidence": 0.9876,
            "box": [[10, 20], [200, 20], [200, 50], [10, 50]],
            "bbox": {
                "x_min": 10,
                "y_min": 20,
                "x_max": 200,
                "y_max": 50,
                "width": 190,
                "height": 30
            }
        }
    ],
    "full_text": "所有识别到的文字",
    "count": 1,
    "screenshot_path": "output/selection_xxx.png",
    "result_path": "output/result_selection_xxx.json"
}
```

## 🎯 主要功能

### 1. 屏幕截图

- **全屏截图**：一键截取整个屏幕
- **选框截图**：通过鼠标拖动选择特定区域
- **可视化选框**：实时显示选框尺寸和位置
- **键盘控制**：Enter确认，ESC取消

### 2. OCR识别

- **高精度识别**：基于PaddleOCR，支持中英文混合
- **多语言支持**：中文、英文、日文、韩文、法文、德文
- **GPU加速**：支持NVIDIA GPU加速
- **详细信息**：包含文字、置信度、位置坐标

### 3. 数据输出

- **JSON格式**：结构化的识别结果
- **自动保存**：截图和结果自动保存到输出目录
- **终端输出**：可选打印识别结果到终端
- **自定义格式**：支持自定义JSON格式

### 4. API接口

- **简单易用**：提供简洁的编程接口
- **单例模式**：优化资源使用
- **懒加载**：OCR引擎按需加载
- **批量处理**：支持批量识别多个图片

## 🔧 技术栈

| 技术 | 用途 |
|------|------|
| Python | 主要编程语言 |
| PaddleOCR | OCR识别引擎 |
| PyQt5 | GUI界面和选框功能 |
| mss | 屏幕截图 |
| OpenCV | 图像处理 |
| Pillow | 图像读写 |
| NumPy | 数值计算 |

## 📖 文档

- **README.md**：项目说明和基本用法
- **EXAMPLES.md**：详细使用示例和常见场景
- **命令行帮助**：`python main.py --help`

## 🎮 交互式测试

运行交互式测试工具：

```bash
python test_tool.py
```

功能：
- 选框截图识别
- 全屏截图识别
- 识别本地图片
- 切换语言
- 实时查看结果

## 💼 应用场景

- Boss直聘职位信息提取
- 招聘网站信息抓取
- 屏幕文字识别
- 图片文字提取
- 自动化测试
- 数据录入辅助

## 🔍 高级功能

### 关键词提取

```python
parser = BossVisionParser()

image = parser.screen_capture.capture_selection()

# 提取包含特定关键词的文字
keywords = ['薪资', '职位', '经验']
results = parser.extract_keywords(image, keywords)
```

### 置信度过滤

```python
result = parser.recognize_image(image, return_details=True)

# 只保留高置信度结果
filtered = [item for item in result if item['confidence'] > 0.8]
```

### 批量处理

```python
import os

parser = BossVisionParser()

for filename in os.listdir('./images'):
    result = parser.recognize_file(f'./images/{filename}')
    print(f"{filename}: {result['count']} 处文字")
```

## ❓ 常见问题

### 1. 安装失败

尝试使用国内镜像源：

```bash
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### 2. OCR速度慢

- 首次运行会下载模型，之后速度提升
- 启用GPU加速：`python main.py --gpu`

### 3. 识别不准确

- 确保截图清晰
- 调整截图区域大小
- 尝试图像预处理

### 4. PyQt5窗口问题

```bash
pip uninstall PyQt5
pip install PyQt5
```

## 📄 许可证

MIT License

## 👥 作者

视觉解析工具开发团队

## 🤝 贡献

欢迎提交Issue和Pull Request！

---

**祝你使用愉快！** 🎉

如有问题，请查看 [EXAMPLES.md](EXAMPLES.md) 或运行 `python main.py --help`