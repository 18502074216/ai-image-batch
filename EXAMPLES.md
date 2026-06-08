# Usage Examples

## Example 1: Organize Travel Photos

```bash
ai-image classify ./vacation_2026 \
  --output ./organized \
  --categories "风景" "人物" "美食" "建筑"
```

Output structure:
```
organized/
├── 风景/
│   ├── 2026-05-01_beach_sunset_001.jpg
│   └── 2026-05-02_mountain_view_002.jpg
├── 人物/
│   └── 2026-05-01_family_photo_001.jpg
├── 美食/
└── 建筑/
```

## Example 2: Extract Invoice Data

```python
from ai_image_batch import ImageProcessor

processor = ImageProcessor(api_key="your-key")

# Extract text from receipts
texts = processor.extract_text(
    input_dir="./receipts",
    languages=["zh", "en"]
)

# Process extracted text
for image_path, text in texts.items():
    print(f"Invoice: {image_path}")
    print(f"Content: {text}\n")
```

## Example 3: Clean Up Photo Library

```bash
# Step 1: Find and remove duplicates
ai-image dedupe ./photos \
  --similarity 0.95 \
  --move-duplicates ./duplicates \
  --keep best

# Step 2: Compress remaining images
ai-image compress ./photos \
  --output ./compressed \
  --quality 85 \
  --format jpeg

# Step 3: Smart rename
ai-image rename ./compressed \
  --template "{date}_{description}"
```

## Example 4: Batch OCR for Screenshots

```bash
# Extract text from all screenshots
ai-image ocr ./screenshots \
  --output extracted_text.txt \
  --languages zh en

# Or export as JSON
ai-image ocr ./screenshots \
  --output data.json \
  --format json
```

## Example 5: Python API - Custom Workflow

```python
from ai_image_batch import ImageProcessor
from pathlib import Path

# Initialize
processor = ImageProcessor(api_key="your-openai-key")

# 1. Classify images
print("Classifying images...")
results = processor.classify_images(
    input_dir="./photos",
    output_dir="./sorted",
    categories=["人物", "风景", "其他"]
)

# 2. Extract text from document category
doc_dir = Path("./sorted/文档")
if doc_dir.exists():
    print("Extracting text from documents...")
    texts = processor.extract_text(
        input_dir=doc_dir,
        output_format="dict"
    )
    
    # Save to file
    with open("extracted_texts.txt", "w", encoding="utf-8") as f:
        for path, text in texts.items():
            f.write(f"=== {path} ===\n{text}\n\n")

# 3. Find duplicates
print("Finding duplicates...")
dupes = processor.find_duplicates(
    input_dir="./sorted",
    similarity_threshold=0.95,
    action="report"
)

print(f"Found {dupes['total_duplicates']} duplicates")

# 4. Compress images
print("Compressing images...")
stats = processor.compress_images(
    input_dir="./sorted",
    output_dir="./compressed",
    quality=85
)

print(f"Space saved: {stats['space_saved'] / 1024 / 1024:.2f} MB")
```

## Example 6: Automated Workflow Script

```python
#!/usr/bin/env python3
"""
Automated image organization workflow
"""

import os
from pathlib import Path
from ai_image_batch import ImageProcessor

def organize_photos(input_dir: str):
    """
    Complete photo organization workflow
    """
    processor = ImageProcessor(
        api_key=os.getenv("OPENAI_API_KEY")
    )
    
    base_dir = Path(input_dir)
    
    # Step 1: Remove duplicates
    print("🔍 Finding duplicates...")
    dupes = processor.find_duplicates(
        input_dir=base_dir,
        similarity_threshold=0.95,
        action="move"
    )
    print(f"  Moved {dupes['total_duplicates']} duplicates")
    
    # Step 2: Classify remaining images
    print("📂 Classifying images...")
    results = processor.classify_images(
        input_dir=base_dir,
        output_dir=base_dir / "sorted",
        categories=["人物", "风景", "文档", "截图", "其他"]
    )
    print(f"  Organized {results['total']} images")
    
    # Step 3: Smart rename
    print("✏️ Renaming images...")
    processor.smart_rename(
        input_dir=base_dir / "sorted",
        template="{date}_{description}_{index}"
    )
    
    # Step 4: Compress
    print("🗜️ Compressing images...")
    stats = processor.compress_images(
        input_dir=base_dir / "sorted",
        output_dir=base_dir / "final",
        quality=85
    )
    
    print(f"\n✅ Done!")
    print(f"   Space saved: {stats['space_saved'] / 1024 / 1024:.2f} MB")

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python organize.py <photo_directory>")
        sys.exit(1)
    
    organize_photos(sys.argv[1])
```

Run it:
```bash
python organize.py ./my_photos
```
