"""
生成测试图片
用于测试OCR功能
"""
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import os


def create_test_image_with_text(text, output_path, font_size=32):
    """
    创建包含文字的测试图片

    Args:
        text: 要显示的文字
        output_path: 输出路径
        font_size: 字体大小
    """
    # 创建白色背景
    width = 800
    height = 400
    img = Image.new('RGB', (width, height), color='white')
    draw = ImageDraw.Draw(img)

    # 尝试使用中文字体
    try:
        # Windows 中文字体
        font = ImageFont.truetype("C:/Windows/Fonts/msyh.ttc", font_size)
    except:
        try:
            # Linux/Mac 中文字体
            font = ImageFont.truetype("/System/Library/Fonts/PingFang.ttc", font_size)
        except:
            # 默认字体
            font = ImageFont.load_default()

    # 计算文字位置
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    x = (width - text_width) // 2
    y = (height - text_height) // 2

    # 绘制文字
    draw.text((x, y), text, fill='black', font=font)

    # 保存图片
    img.save(output_path)
    print(f"测试图片已保存: {output_path}")


def create_boss_test_images():
    """创建Boss直聘相关的测试图片"""

    output_dir = "test_images"
    os.makedirs(output_dir, exist_ok=True)

    # 测试图片1：职位信息
    text1 = """
    职位名称: Python高级开发工程师
    薪资: 20K-40K
    经验要求: 3-5年
    学历要求: 本科
    公司名称: 某某科技有限公司
    工作地点: 北京市朝阳区
    """
    create_test_image_with_text(text1.strip(), f"{output_dir}/job_info_1.png", font_size=24)

    # 测试图片2：简单文字
    text2 = "Hello World 你好世界"
    create_test_image_with_text(text2, f"{output_dir}/simple_text.png", font_size=48)

    # 测试图片3：英文
    text3 = """
    Software Engineer
    Salary: $100,000 - $150,000
    Experience: 5+ years
    Location: San Francisco, CA
    """
    create_test_image_with_text(text3.strip(), f"{output_dir}/english_text.png", font_size=28)

    # 测试图片4：混合文本
    text4 = "Boss直聘 - 找工作 上Boss直聘"
    create_test_image_with_text(text4, f"{output_dir}/boss_brand.png", font_size=36)

    print(f"\n所有测试图片已生成在 {output_dir}/ 目录下")


def create_image_with_multiple_boxes():
    """创建包含多个文字框的测试图片"""
    output_dir = "test_images"
    os.makedirs(output_dir, exist_ok=True)

    # 创建白色背景
    width = 600
    height = 400
    img = Image.new('RGB', (width, height), color='white')
    draw = ImageDraw.Draw(img)

    try:
        font = ImageFont.truetype("C:/Windows/Fonts/msyh.ttc", 24)
    except:
        font = ImageFont.load_default()

    # 在不同位置绘制文字
    texts = [
        ("职位: Python开发", 50, 50),
        ("薪资: 15K-25K", 50, 100),
        ("经验: 1-3年", 50, 150),
        ("学历: 本科", 50, 200),
    ]

    for text, x, y in texts:
        draw.text((x, y), text, fill='black', font=font)

    img.save(f"{output_dir}/multiple_boxes.png")
    print(f"多框测试图片已保存: {output_dir}/multiple_boxes.png")


if __name__ == "__main__":
    print("=" * 60)
    print("生成测试图片")
    print("=" * 60)

    create_boss_test_images()
    create_image_with_multiple_boxes()

    print("\n可以使用以下命令测试:")
    print(f'python main.py --mode file --image test_images/job_info_1.png --print')
    print(f'python test_tool.py')