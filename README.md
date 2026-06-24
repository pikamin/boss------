# Boss直聘视觉解析工具

一个基于Python的视觉解析识别工具，支持屏幕截图（全屏/选框）和OCR文字识别，输出JSON格式结果。

## 功能特性

- ✅ **全屏截图**：一键截取整个屏幕
- ✅ **选框截图**：通过鼠标拖动选择特定区域
- ✅ **OCR识别**：基于PaddleOCR的高精度文字识别
- ✅ **多语言支持**：中文、英文、日文、韩文等
- ✅ **JSON输出**：结构化的识别结果，包含文字、位置、置信度等信息
- ✅ **GPU加速**：支持GPU加速，提升识别速度

## 环境要求

- Python 3.7+
- Windows/Linux/MacOS

## 安装

### 1. 克隆或下载项目

```bash
cd D:\vscode\vscode文件\boss直聘视觉解析
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

## 使用方法

### 基本命令

```bash
# 选框截图并识别（默认模式）
python main.py

# 全屏截图并识别
python main.py --mode full

# 识别本地图片文件
python main.py --mode file --image path/to/image.png

# 指定输出目录
python main.py --output ./my_output

# 指定识别语言
python main.py --lang en  # 英文
python main.py --lang ch  # 中文（默认）

# 启用GPU加速
python main.py --gpu

# 打印识别结果到终端
python main.py --print

# 不保存文件（只输出到终端）
python main.py --no-save --print
```

### 命令行参数说明

| 参数 | 简写 | 说明 | 可选值 |
|------|------|------|--------|
| `--mode` | `-m` | 截图模式 | `full`（全屏）、`selection`（选框）、`file`（文件） |
| `--image` | `-i` | 图片文件路径 | 文件路径字符串 |
| `--output` | `-o` | 输出目录 | 目录路径（默认：`./output`） |
| `--lang` | `-l` | OCR识别语言 | `ch`（中文）、`en`（英文）、`japan`（日文）、`korean`（韩文）等 |
| `--gpu` | - | 使用GPU加速 | 布尔标志 |
| `--no-save` | - | 不保存截图和结果 | 布尔标志 |
| `--print` | `-p` | 打印识别结果到终端 | 布尔标志 |

### 使用示例

#### 示例1：选框截图识别

```bash
python main.py
```

操作步骤：
1. 运行命令后，屏幕会出现一个透明窗口
2. 按住鼠标左键拖动选择要识别的区域
3. 松开鼠标，按 **Enter** 确认或按 **ESC** 取消
4. 等待OCR识别完成

#### 示例2：全屏截图识别

```bash
python main.py --mode full --print
```

#### 示例3：识别本地图片

```bash
python main.py --mode file --image test.png --print
```

## 输出格式

### JSON结果结构

```json
{
    "timestamp": "20240623_183045",
    "capture_type": "selection",
    "screenshot_path": "output/screenshot_selection_20240623_183045.png",
    "language": "ch",
    "total_text_count": 3,
    "texts": [
        {
            "text": "识别到的文字",
            "confidence": 0.9876,
            "box": [[x1, y1], [x2, y2], [x3, y3], [x4, y4]],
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
    "full_text": "所有识别到的文字\n按行合并"
}
```

### 字段说明

- `timestamp`: 时间戳
- `capture_type`: 截图类型（full_screen/selection/image_file）
- `screenshot_path`: 截图保存路径
- `language`: 识别语言
- `total_text_count`: 识别到的文字块数量
- `texts`: 详细识别结果数组
  - `text`: 识别到的文字内容
  - `confidence`: 识别置信度（0-1）
  - `box`: 四个顶点的坐标 [[x1,y1], [x2,y2], [x3,y3], [x4,y4]]
  - `bbox`: 边界框信息
    - `x_min`, `y_min`: 左上角坐标
    - `x_max`, `y_max`: 右下角坐标
    - `width`, `height`: 宽度和高度
- `full_text`: 所有文字合并后的完整文本

## 代码结构

```
boss直聘视觉解析/
├── main.py              # 主程序入口
├── screen_capture.py    # 屏幕截图模块
├── ocr_engine.py        # OCR识别引擎
├── config.py            # 配置文件
├── requirements.txt     # 依赖列表
└── README.md           # 使用说明
```

## 快速开始代码示例

```python
from screen_capture import capture_selection
from ocr_engine import OCREngine
import json

# 截取选框区域
image = capture_selection()

if image:
    # 初始化OCR引擎
    ocr = OCREngine(lang="ch")

    # 识别文字
    result = ocr.recognize(image, return_details=True)

    # 输出JSON结果
    json_str = json.dumps(result, ensure_ascii=False, indent=4)
    print(json_str)
```

## 常见问题

### 1. 安装依赖时出错

如果安装PaddleOCR失败，可以尝试使用清华镜像源：

```bash
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple paddlepaddle paddleocr
```

### 2. OCR识别速度慢

- 首次运行会下载模型文件，之后速度会提升
- 如果有NVIDIA GPU，可以启用GPU加速：`python main.py --gpu`

### 3. 识别准确率不高

- 确保图片清晰，避免模糊或扭曲
- 尝试调整截图区域大小
- 对于特定场景，可以考虑训练自定义模型

### 4. PyQt5窗口显示问题

确保安装了PyQt5：

```bash
pip install PyQt5
```

## 技术栈

- **截图**: mss, PyQt5, OpenCV
- **OCR**: PaddleOCR
- **图像处理**: Pillow, NumPy
- **JSON处理**: json

## 许可证

MIT License

## 作者

视觉解析工具开发团队