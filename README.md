# AI Image Batch Processor

[English](#english) | [中文](#中文)

---

## 中文

AI 驱动的图片批量处理工具，支持智能识别、自动分类、内容提取等功能。

### ✨ 核心功能

#### 1. 智能图片分类
- 自动识别图片内容（人物、风景、文档、截图等）
- 按内容类型自动分类到不同文件夹
- 支持自定义分类规则

#### 2. 文字内容提取（OCR）
- 批量提取图片中的文字
- 支持中英文混合识别
- 导出为 TXT/JSON/Excel 格式

#### 3. 图片智能命名
- 根据图片内容生成描述性文件名
- 避免文件名冲突
- 支持自定义命名模板

#### 4. 图片质量分析
- 自动检测模糊、过曝、欠曝图片
- 识别重复或相似图片
- 生成质量报告

#### 5. 批量压缩与格式转换
- 智能压缩保持画质
- 批量转换格式（PNG/JPEG/WebP）
- 自动优化图片尺寸

#### 6. 内容审核
- 检测敏感内容
- 标记需要人工复核的图片
- 生成审核报告

### 📦 安装

#### 方式 1：pip 安装

```bash
pip install ai-image-batch
```

#### 方式 2：从源码安装

```bash
git clone https://github.com/18502074216/ai-image-batch.git
cd ai-image-batch
pip install -e .
```

### 🚀 快速开始

#### 命令行使用

```bash
# 智能分类图片
ai-image classify ./photos --output ./sorted

# 批量 OCR 提取文字
ai-image ocr ./screenshots --output text.txt

# 智能重命名
ai-image rename ./images --prefix "travel"

# 检测重复图片
ai-image dedupe ./photos --move-duplicates ./duplicates

# 批量压缩
ai-image compress ./images --quality 85 --output ./compressed
```

#### Python API 使用

```python
from ai_image_batch import ImageProcessor

# 初始化处理器
processor = ImageProcessor(
    api_key="your-api-key",  # 使用 OpenAI/Claude API
    model="gpt-4-vision"
)

# 批量分类
results = processor.classify_images(
    input_dir="./photos",
    output_dir="./sorted",
    categories=["人物", "风景", "文档", "截图", "其他"]
)

print(f"处理了 {results['total']} 张图片")
print(f"分类结果: {results['categories']}")

# OCR 提取文字
texts = processor.extract_text(
    input_dir="./screenshots",
    languages=["zh", "en"]
)

for image_path, text in texts.items():
    print(f"{image_path}: {text}")

# 智能命名
processor.smart_rename(
    input_dir="./images",
    template="{date}_{description}_{index}",
    max_length=50
)
```

### 🎯 使用场景

#### 场景 1：整理旅行照片

```bash
# 按地点和内容自动分类
ai-image classify ./trip_photos \
  --output ./organized \
  --categories "风景,人物,美食,建筑" \
  --use-gps
```

结果目录结构：
```
organized/
  ├── 风景/
  │   ├── 2026-05-01_西湖全景_001.jpg
  │   └── 2026-05-02_日落_001.jpg
  ├── 人物/
  │   └── 2026-05-01_合影_001.jpg
  ├── 美食/
  └── 建筑/
```

#### 场景 2：提取发票信息

```python
from ai_image_batch import InvoiceProcessor

processor = InvoiceProcessor()

# 批量提取发票信息
invoices = processor.extract_invoices(
    input_dir="./receipts",
    output_format="excel"
)

# 导出为 Excel
processor.export_to_excel(invoices, "invoices.xlsx")
```

输出 Excel 包含：
- 发票号码
- 日期
- 金额
- 商家名称
- 商品明细

#### 场景 3：检测重复照片

```bash
# 查找重复或相似图片
ai-image dedupe ./photos \
  --similarity 0.95 \
  --move-duplicates ./duplicates \
  --keep best
```

保留质量最好的图片，移动重复图片到 `duplicates` 文件夹。

#### 场景 4：批量压缩图片

```bash
# 智能压缩（自动选择最优参数）
ai-image compress ./images \
  --target-size 500KB \
  --keep-aspect-ratio \
  --output ./compressed
```

### ⚙️ 配置

创建 `config.yaml`：

```yaml
api:
  provider: openai  # openai, anthropic, local
  model: gpt-4-vision-preview
  api_key: ${OPENAI_API_KEY}
  
processing:
  batch_size: 10
  parallel: true
  max_workers: 4
  
ocr:
  languages: [zh, en]
  confidence_threshold: 0.8
  
classification:
  default_categories:
    - 人物
    - 风景
    - 文档
    - 截图
    - 其他
  
compression:
  quality: 85
  format: jpeg
  max_dimension: 1920
  
deduplication:
  similarity_threshold: 0.95
  hash_algorithm: phash
```

### 📊 性能

在 M1 MacBook Pro 上测试：

| 操作 | 速度 | 备注 |
|------|------|------|
| 图片分类 | ~2 秒/张 | 使用 GPT-4V |
| OCR 提取 | ~1 秒/张 | 本地 Tesseract |
| 重复检测 | ~0.1 秒/张 | 感知哈希 |
| 压缩转换 | ~0.5 秒/张 | Pillow |

### 🔧 API 密钥

支持多种 AI 服务：

```bash
# OpenAI (推荐)
export OPENAI_API_KEY="sk-..."

# Anthropic Claude
export ANTHROPIC_API_KEY="sk-ant-..."

# 本地模型（需要额外配置）
ai-image config --use-local-model
```

### 📝 开发

```bash
# 克隆仓库
git clone https://github.com/18502074216/ai-image-batch.git
cd ai-image-batch

# 安装开发依赖
pip install -e ".[dev]"

# 运行测试
pytest

# 代码格式化
black .
isort .
```

### 🤝 贡献

欢迎提交 Issue 和 Pull Request！

### 📄 许可

MIT License

---

## English

AI-powered batch image processing tool with smart classification, OCR, and content analysis.

### ✨ Features

- **Smart Classification**: Auto-categorize images by content
- **OCR Text Extraction**: Extract text from images in batch
- **Intelligent Renaming**: Generate descriptive filenames
- **Quality Analysis**: Detect blurry, duplicate, or low-quality images
- **Batch Compression**: Optimize images while maintaining quality
- **Content Moderation**: Flag sensitive or inappropriate content

### 📦 Installation

```bash
pip install ai-image-batch
```

### 🚀 Quick Start

```bash
# Classify images
ai-image classify ./photos --output ./sorted

# Extract text (OCR)
ai-image ocr ./screenshots --output text.txt

# Smart rename
ai-image rename ./images --prefix "vacation"

# Find duplicates
ai-image dedupe ./photos --similarity 0.95

# Batch compress
ai-image compress ./images --quality 85
```

### 🐍 Python API

```python
from ai_image_batch import ImageProcessor

processor = ImageProcessor(api_key="your-key")

# Classify
results = processor.classify_images(
    input_dir="./photos",
    output_dir="./sorted"
)

# OCR
texts = processor.extract_text(input_dir="./screenshots")
```

### 📄 License

MIT License
