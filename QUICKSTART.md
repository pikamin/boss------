# Boss直聘视觉解析工具 - 快速使用指南

## 📦 一分钟上手

### 第一步：安装依赖

```bash
# Windows
install.bat

# 或手动安装
pip install -r requirements.txt
```

### 第二步：运行工具

```bash
# 方式1：交互式测试（推荐）
python test_tool.py

# 方式2：直接使用
python main.py
```

### 第三步：开始使用

1. 屏幕会出现透明窗口
2. 按住鼠标左键拖动选择区域
3. 按 **Enter** 确认，按 **ESC** 取消
4. 自动OCR识别并保存结果

## 🎯 常用命令

```bash
# 选框截图识别（默认）
python main.py

# 全屏截图识别
python main.py --mode full

# 识别本地图片
python main.py --mode file --image test.png

# 打印结果到终端
python main.py --print

# 不保存文件
python main.py --no-save --print

# GPU加速
python main.py --gpu

# 英文识别
python main.py --lang en
```

## 💻 Python API使用

```python
from api import BossVisionParser, quick_selection

# 方式1：使用快速函数
result = quick_selection()
print(result['full_text'])

# 方式2：使用完整API
parser = BossVisionParser()
result = parser.capture_selection()
print(result['full_text'])
```

## 📊 输出格式

识别结果自动保存为JSON格式：

```json
{
    "success": true,
    "texts": [
        {
            "text": "识别到的文字",
            "confidence": 0.9876,
            "bbox": {"x_min": 10, "y_min": 20, ...}
        }
    ],
    "full_text": "完整文字内容",
    "count": 1
}
```

## 📁 输出目录

默认输出目录：`./output/`

包含：
- `screenshot_xxx.png` - 截图文件
- `result_xxx.json` - 识别结果

## 🔧 故障排除

### 安装失败
```bash
# 使用国内镜像源
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### OCR速度慢
- 首次运行需要下载模型，之后会快很多
- 使用GPU加速：`python main.py --gpu`

### 识别不准确
- 确保截图清晰
- 调整选框大小
- 尝试提高截图分辨率

## 📖 详细文档

- **完整文档**: [README.md](README.md)
- **使用示例**: [EXAMPLES.md](EXAMPLES.md)
- **项目说明**: [PROJECT.md](PROJECT.md)

## ❓ 获取帮助

```bash
# 查看命令行帮助
python main.py --help

# 运行交互式测试
python test_tool.py
```

---

**现在就开始使用吧！** 🚀