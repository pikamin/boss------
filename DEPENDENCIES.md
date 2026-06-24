# 依赖说明文档

## 依赖文件说明

项目提供三个依赖文件，适用于不同的使用场景：

### 1. requirements.txt (完整依赖)
包含所有必要的依赖包，确保完整的兼容性。

### 2. requirements-minimal.txt (最小依赖)
只包含项目直接使用的核心依赖包。PaddleOCR会自动安装其依赖。

### 3. requirements-full.txt (详细依赖) - 可选
包含所有可能的依赖和可选功能支持。

---

## 核心依赖

### OCR 相关

| 包名 | 版本 | 用途 |
|------|------|------|
| paddlepaddle | 2.5.2 | PaddlePaddle深度学习框架 |
| paddleocr | 2.7.0.3 | PaddleOCR文字识别库 |

### 图像处理

| 包名 | 版本 | 用途 |
|------|------|------|
| Pillow | 10.1.0 | Python图像处理库 |
| opencv-python | 4.8.1.78 | OpenCV计算机视觉库 |
| opencv-contrib-python | 4.8.1.78 | OpenCV扩展模块 |
| numpy | 1.26.2 | 数值计算库 |

### GUI 和屏幕截图

| 包名 | 版本 | 用途 |
|------|------|------|
| PyQt5 | 5.15.10 | Qt5 Python绑定，用于GUI界面 |
| PyQt5-sip | 12.13.0 | PyQt5的SIP绑定 |
| mss | 9.0.1 | 跨平台屏幕截图库 |

### PaddleOCR 依赖

| 包名 | 版本 | 用途 |
|------|------|------|
| shapely | 2.0.2 | 几何计算库 |
| scikit-image | 0.22.0 | 图像处理算法库 |
| imgaug | 0.4.0 | 图像增强库 |
| pyclipper | 1.3.0.post5 | 多边形裁剪库 |
| lmdb | 1.4.1 | Lightning内存数据库 |
| tqdm | 4.66.1 | 进度条显示 |

### 其他工具

| 包名 | 版本 | 用途 |
|------|------|------|
| six | 1.16.0 | Python 2/3兼容库 |

---

## 安装方法

### 方法1：安装完整依赖（推荐）

```bash
pip install -r requirements.txt
```

### 方法2：安装最小依赖

```bash
pip install -r requirements-minimal.txt
```

### 方法3：手动安装核心依赖

```bash
# 安装PaddlePaddle
pip install paddlepaddle

# 安装PaddleOCR（会自动安装依赖）
pip install paddleocr

# 安装其他依赖
pip install Pillow opencv-python numpy PyQt5 mss
```

---

## GPU 版本安装

如果你有NVIDIA GPU并想要使用GPU加速：

### CUDA 11.8 版本

```bash
pip install paddlepaddle-gpu==2.5.2 -i https://mirror.baidu.com/pypi/simple
```

### CUDA 12.0 版本

```bash
pip install paddlepaddle-gpu==2.5.2.post120 -i https://mirror.baidu.com/pypi/simple
```

### 注意事项

1. 确保已安装CUDA和cuDNN
2. 检查CUDA版本兼容性
3. 使用 `python main.py --gpu` 启用GPU加速

---

## 国内镜像源

如果下载速度慢，可以使用国内镜像源：

### 清华镜像源

```bash
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### 阿里云镜像源

```bash
pip install -r requirements.txt -i https://mirrors.aliyun.com/pypi/simple/
```

### 百度云镜像源

```bash
pip install -r requirements.txt -i https://mirror.baidu.com/pypi/simple
```

---

## 依赖冲突处理

### 问题1：OpenCV 版本冲突

如果遇到OpenCV版本冲突：

```bash
# 卸载所有OpenCV相关包
pip uninstall opencv-python opencv-contrib-python opencv-python-headless

# 重新安装指定版本
pip install opencv-python==4.8.1.78
```

### 问题2：PyQt5 安装失败

如果PyQt5安装失败：

```bash
# 先安装SIP
pip install PyQt5-sip==12.13.0

# 再安装PyQt5
pip install PyQt5==5.15.10
```

### 问题3：PaddleOCR 依赖问题

如果PaddleOCR依赖有问题：

```bash
# 单独安装PaddleOCR依赖
pip install shapely scikit-image imgaug pyclipper lmdb tqdm

# 然后安装PaddleOCR
pip install paddleocr
```

### 问题4：NumPy 版本不兼容

如果NumPy版本不兼容：

```bash
# 检查当前NumPy版本
pip show numpy

# 升级或降级到指定版本
pip install numpy==1.26.2
```

---

## 虚拟环境安装

推荐使用虚拟环境来隔离依赖：

### 创建虚拟环境

```bash
# Windows
python -m venv venv

# Linux/Mac
python3 -m venv venv
```

### 激活虚拟环境

```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 安装依赖

```bash
pip install -r requirements.txt
```

### 退出虚拟环境

```bash
deactivate
```

---

## 依赖检查

安装完成后，可以检查依赖是否正确安装：

```bash
# 检查所有依赖
pip list

# 检查特定包
pip show paddleocr
pip show PyQt5
pip show opencv-python
```

---

## 测试依赖

运行测试工具验证依赖是否正确：

```bash
python test_tool.py
```

如果所有依赖正确安装，测试工具应该能够正常启动。

---

## 常见问题

### Q1: 安装PaddleOCR很慢怎么办？

A: PaddleOCR首次运行会自动下载模型文件，之后会快很多。也可以手动下载模型并指定路径。

### Q2: 是否可以不安装GPU版本？

A: 可以。CPU版本使用 `paddlepaddle` 而不是 `paddlepaddle-gpu`，但识别速度会慢一些。

### Q3: requirements.txt 和 requirements-minimal.txt 有什么区别？

A: requirements.txt 包含所有依赖以确保兼容性；requirements-minimal.txt 只包含核心依赖，PaddleOCR会自动安装其依赖。

### Q4: 可以升级依赖版本吗？

A: 可以尝试，但建议先测试兼容性。某些版本升级可能导致功能异常。

---

## 卸载依赖

如果需要卸载所有依赖：

```bash
pip freeze | xargs pip uninstall -y
```

或者手动卸载：

```bash
pip uninstall paddleocr paddlepaddle Pillow opencv-python PyQt5 mss numpy shapely scikit-image imgaug pyclipper lmdb tqdm six
```

---

## 更新日志

| 日期 | 更新内容 |
|------|----------|
| 2024-06-23 | 初始版本，添加完整依赖列表 |

---

**如有问题，请查看 [README.md](README.md) 或 [EXAMPLES.md](EXAMPLES.md)**