"""
Command-line interface for AI Image Batch Processor
"""

import argparse
import sys
from pathlib import Path
from ai_image_batch import ImageProcessor


def main():
    parser = argparse.ArgumentParser(
        description="AI Image Batch Processor",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Classify images
  ai-image classify ./photos --output ./sorted
  
  # Extract text (OCR)
  ai-image ocr ./screenshots --output text.txt
  
  # Smart rename
  ai-image rename ./images --prefix "vacation"
  
  # Find duplicates
  ai-image dedupe ./photos --similarity 0.95
  
  # Compress images
  ai-image compress ./images --quality 85
"""
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # Classify command
    classify_parser = subparsers.add_parser("classify", help="Classify images")
    classify_parser.add_argument("input", help="Input directory")
    classify_parser.add_argument("--output", "-o", required=True, help="Output directory")
    classify_parser.add_argument("--categories", nargs="+", help="Custom categories")
    classify_parser.add_argument("--batch-size", type=int, default=10, help="Batch size")
    
    # OCR command
    ocr_parser = subparsers.add_parser("ocr", help="Extract text from images")
    ocr_parser.add_argument("input", help="Input directory")
    ocr_parser.add_argument("--output", "-o", help="Output file")
    ocr_parser.add_argument("--languages", nargs="+", default=["zh", "en"], help="Languages")
    ocr_parser.add_argument("--format", choices=["txt", "json", "excel"], default="txt")
    
    # Rename command
    rename_parser = subparsers.add_parser("rename", help="Smart rename images")
    rename_parser.add_argument("input", help="Input directory")
    rename_parser.add_argument("--prefix", help="Filename prefix")
    rename_parser.add_argument("--template", default="{date}_{description}_{index}")
    rename_parser.add_argument("--dry-run", action="store_true", help="Preview only")
    
    # Dedupe command
    dedupe_parser = subparsers.add_parser("dedupe", help="Find duplicate images")
    dedupe_parser.add_argument("input", help="Input directory")
    dedupe_parser.add_argument("--similarity", type=float, default=0.95)
    dedupe_parser.add_argument("--move-duplicates", help="Move duplicates to directory")
    dedupe_parser.add_argument("--keep", choices=["first", "best"], default="best")
    
    # Compress command
    compress_parser = subparsers.add_parser("compress", help="Compress images")
    compress_parser.add_argument("input", help="Input directory")
    compress_parser.add_argument("--output", "-o", required=True, help="Output directory")
    compress_parser.add_argument("--quality", type=int, default=85, help="Quality (1-100)")
    compress_parser.add_argument("--target-size", type=int, help="Target size in KB")
    compress_parser.add_argument("--format", choices=["jpeg", "png", "webp"], default="jpeg")
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    # Initialize processor
    processor = ImageProcessor()
    
    # Execute command
    if args.command == "classify":
        results = processor.classify_images(
            input_dir=args.input,
            output_dir=args.output,
            categories=args.categories,
            batch_size=args.batch_size
        )
        print(f"✅ Classified {results['total']} images")
        for cat, count in results['categories'].items():
            print(f"  {cat}: {count}")
    
    elif args.command == "ocr":
        texts = processor.extract_text(
            input_dir=args.input,
            languages=args.languages,
            output_format=args.format
        )
        if args.output:
            # Save to file
            print(f"✅ Extracted text saved to {args.output}")
        else:
            print(texts)
    
    elif args.command == "rename":
        results = processor.smart_rename(
            input_dir=args.input,
            template=args.template,
            dry_run=args.dry_run
        )
        action = "Would rename" if args.dry_run else "Renamed"
        print(f"✅ {action} {len(results)} images")
    
    elif args.command == "dedupe":
        results = processor.find_duplicates(
            input_dir=args.input,
            similarity_threshold=args.similarity,
            action="move" if args.move_duplicates else "report"
        )
        print(f"✅ Found {results['total_duplicates']} duplicates in {results['duplicate_groups']} groups")
    
    elif args.command == "compress":
        results = processor.compress_images(
            input_dir=args.input,
            output_dir=args.output,
            quality=args.quality,
            target_size=args.target_size,
            format=args.format
        )
        print(f"✅ Compressed {results['total_images']} images")
        print(f"   Space saved: {results['space_saved'] / 1024 / 1024:.2f} MB")


if __name__ == "__main__":
    main()
