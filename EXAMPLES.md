# 使用示例

本文档提供了Boss直聘视觉解析工具的详细使用示例。

## 目录

- [快速开始](#快速开始)
- [命令行使用](#命令行使用)
- [Python API使用](#python-api使用)
- [常见场景](#常见场景)
- [高级用法](#高级用法)

## 快速开始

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

### 2. 运行测试

```bash
python test_tool.py
```

## 命令行使用

### 基本示例

#### 示例1: 选框截图识别（最常用）

```bash
python main.py
```

操作流程：
1. 屏幕出现透明窗口
2. 鼠标拖动选择区域
3. 按Enter确认 / 按ESC取消
4. 自动OCR识别并保存结果

#### 示例2: 全屏截图识别

```bash
python main.py --mode full
```

#### 示例3: 识别本地图片

```bash
python main.py --mode file --image test.png
```

#### 示例4: 打印识别结果到终端

```bash
python main.py --print
```

#### 示例5: 不保存文件，只输出到终端

```bash
python main.py --no-save --print
```

### 参数组合示例

#### 示例6: 全屏截图，输出到指定目录，打印结果

```bash
python main.py --mode full --output ./my_output --print
```

#### 示例7: 英文OCR，GPU加速

```bash
python main.py --lang en --gpu
```

#### 示例8: 日文OCR，全屏截图

```bash
python main.py --mode full --lang japan
```

## Python API使用

### 导入API

```python
from api import BossVisionParser, quick_selection, quick_fullscreen, quick_recognize
```

### 基本API调用

#### 示例1: 选框截图识别

```python
# 创建解析器实例
parser = BossVisionParser(lang="ch")

# 选框截图并识别
result = parser.capture_selection(save=False)

if result:
    print(f"识别到 {result['count']} 处文字")
    print(result['full_text'])
    
    # 获取详细信息
    for item in result['texts']:
        print(f"文字: {item['text']}")
        print(f"置信度: {item['confidence']}")
        print(f"位置: {item['bbox']}")
```

#### 示例2: 全屏截图识别

```python
parser = BossVisionParser(lang="ch")

# 全屏截图并识别
result = parser.capture_full_screen(save=False)

if result:
    print(result['full_text'])
```

#### 示例3: 识别本地图片

```python
parser = BossVisionParser(lang="ch")

# 识别图片文件
result = parser.recognize_file("test.png", save=False)

if result:
    print(result['full_text'])
```

#### 示例4: 快速函数调用

```python
# 快速选框截图
result = quick_selection(lang="ch")
if result:
    print(result['full_text'])

# 快速全屏截图
result = quick_fullscreen(lang="ch")
if result:
    print(result['full_text'])

# 快速识别文件
result = quick_recognize("test.png", lang="ch")
if result:
    print(result['full_text'])
```

### 高级API用法

#### 示例5: 保存截图和结果

```python
parser = BossVisionParser(output_dir="./output")

# 自动保存截图和JSON结果
result = parser.capture_selection(save=True)

print(f"截图保存路径: {result['screenshot_path']}")
print(f"结果保存路径: {result['result_path']}")
```

#### 示例6: 只获取文字（不含位置信息）

```python
parser = BossVisionParser()

# 选框截图
image = parser.screen_capture.capture_selection()

# 只获取文字列表
texts = parser.get_texts_only(image)

for text in texts:
    print(text)
```

#### 示例7: 提取关键词

```python
parser = BossVisionParser()

# 选框截图
image = parser.screen_capture.capture_selection()

# 提取包含特定关键词的文字块
keywords = ['薪资', '职位', '经验', '学历']
results = parser.extract_keywords(image, keywords)

for keyword, items in results.items():
    print(f"\n关键词: {keyword}")
    for item in items:
        print(f"  - {item['text']} (置信度: {item['confidence']:.2%})")
```

#### 示例8: 获取详细位置信息

```python
parser = BossVisionParser()

image = parser.screen_capture.capture_selection()
result = parser.recognize_image(image, return_details=True)

for item in result:
    print(f"文字: {item['text']}")
    print(f"四个顶点: {item['box']}")
    print(f"边界框: x={item['bbox']['x_min']}, y={item['bbox']['y_min']}, "
          f"width={item['bbox']['width']}, height={item['bbox']['height']}")
```

## 常见场景

### 场景1: Boss直聘职位信息提取

```python
from api import BossVisionParser

parser = BossVisionParser(lang="ch")

print("请选择Boss直聘职位信息区域...")
result = parser.capture_selection(save=False)

if result:
    # 提取关键信息
    keywords = ['职位', '薪资', '经验', '学历', '公司']
    keyword_results = parser.extract_keywords(result['image'], keywords)
    
    print("\n=== 职位信息 ===")
    for keyword, items in keyword_results.items():
        if items:
            print(f"{keyword}: {items[0]['text']}")
```

### 场景2: 批量识别多个图片

```python
from api import BossVisionParser
import os

parser = BossVisionParser(output_dir="./batch_output")

# 遍历目录中的所有图片
image_dir = "./images"
for filename in os.listdir(image_dir):
    if filename.lower().endswith(('.png', '.jpg', '.jpeg')):
        image_path = os.path.join(image_dir, filename)
        
        print(f"正在识别: {filename}")
        result = parser.recognize_file(image_path, save=True)
        
        print(f"  识别到 {result['count']} 处文字")
        print(f"  结果已保存: {result['result_path']}")
```

### 场景3: 定时监控屏幕区域

```python
from api import BossVisionParser
import time
import datetime

parser = BossVisionParser(lang="ch", output_dir="./monitor")

print("开始监控屏幕（每30秒截图一次）")
print("按Ctrl+C停止...")

try:
    while True:
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{timestamp}] 截图中...")
        
        result = parser.capture_full_screen(save=True)
        
        if result:
            print(f"  识别到 {result['count']} 处文字")
        
        time.sleep(30)  # 每30秒执行一次
        
except KeyboardInterrupt:
    print("\n监控已停止")
```

### 场景4: 搜索特定文字

```python
from api import BossVisionParser

parser = BossVisionParser()

# 选框截图
image = parser.screen_capture.capture_selection()
result = parser.recognize_image(image, return_details=True)

# 搜索目标文字
target_text = "Python"
found = False

for item in result:
    if target_text.lower() in item['text'].lower():
        found = True
        print(f"找到目标文字!")
        print(f"文字: {item['text']}")
        print(f"置信度: {item['confidence']:.2%}")
        print(f"位置: {item['bbox']}")

if not found:
    print("未找到目标文字")
```

## 高级用法

### 1. 自定义输出格式

```python
from api import BossVisionParser
import json

parser = BossVisionParser()

result = parser.capture_selection(save=False)

if result:
    # 自定义JSON格式
    custom_format = {
        "version": "1.0",
        "timestamp": result.get('timestamp'),
        "data": [
            {
                "content": item['text'],
                "confidence": item['confidence'],
                "position": item['bbox']
            }
            for item in result['texts']
        ]
    }
    
    print(json.dumps(custom_format, ensure_ascii=False, indent=2))
```

### 2. 图像预处理

```python
from api import BossVisionParser
import cv2
import numpy as np

parser = BossVisionParser()

# 截图
image = parser.screen_capture.capture_selection()

# 图像预处理（可选）
gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
blurred = cv2.GaussianBlur(gray, (3, 3), 0)
enhanced = cv2.convertScaleAbs(blurred, alpha=1.2, beta=30)

# 识别预处理后的图像
result = parser.recognize_image(enhanced, return_details=True)

for item in result:
    print(f"{item['text']} (置信度: {item['confidence']:.2%})")
```

### 3. 多语言识别

```python
from api import BossVisionParser

# 创建多个语言的解析器
parsers = {
    '中文': BossVisionParser(lang="ch"),
    '英文': BossVisionParser(lang="en"),
    '日文': BossVisionParser(lang="japan"),
}

image_path = "mixed_text.png"

for lang_name, parser in parsers.items():
    print(f"\n=== {lang_name}识别结果 ===")
    result = parser.recognize_file(image_path, save=False)
    
    if result:
        print(result['full_text'])
```

### 4. 置信度过滤

```python
from api import BossVisionParser

parser = BossVisionParser()

image = parser.screen_capture.capture_selection()
result = parser.recognize_image(image, return_details=True)

# 只保留高置信度的结果（> 0.8）
min_confidence = 0.8
filtered_results = [item for item in result if item['confidence'] > min_confidence]

print(f"原始结果: {len(result)} 条")
print(f"高置信度结果: {len(filtered_results)} 条")

for item in filtered_results:
    print(f"{item['text']} (置信度: {item['confidence']:.2%})")
```

## 故障排除

### 问题1: OCR识别速度慢

**解决方法:**
```python
# 使用GPU加速
parser = BossVisionParser(use_gpu=True)
```

### 问题2: 截图窗口显示异常

**解决方法:**
```bash
# 重新安装PyQt5
pip uninstall PyQt5
pip install PyQt5
```

### 问题3: 识别结果不准确

**解决方法:**
```python
# 1. 提高截图质量
# 2. 使用图像预处理
# 3. 调整图片大小（建议高度在32-2400之间）
```

## 更多帮助

- 查看完整文档: `README.md`
- 查看命令行帮助: `python main.py --help`
- 运行测试工具: `python test_tool.py`