"""
Main image processor combining all functionalities
"""

import os
from pathlib import Path
from typing import Dict, List, Optional, Union
from .classifier import ImageClassifier
from .ocr import OCRExtractor
from .deduplicator import ImageDeduplicator
from .compressor import ImageCompressor


class ImageProcessor:
    """
    Main processor for batch image operations
    """
    
    def __init__(
        self,
        api_key: Optional[str] = None,
        model: str = "gpt-4-vision-preview",
        provider: str = "openai"
    ):
        """
        Initialize the image processor
        
        Args:
            api_key: API key for AI services
            model: AI model to use
            provider: AI service provider (openai, anthropic, local)
        """
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        self.model = model
        self.provider = provider
        
        # Initialize sub-processors
        self.classifier = ImageClassifier(api_key=self.api_key, model=self.model)
        self.ocr = OCRExtractor()
        self.deduplicator = ImageDeduplicator()
        self.compressor = ImageCompressor()
    
    def classify_images(
        self,
        input_dir: Union[str, Path],
        output_dir: Union[str, Path],
        categories: Optional[List[str]] = None,
        batch_size: int = 10
    ) -> Dict:
        """
        Classify images and organize them into folders
        
        Args:
            input_dir: Input directory containing images
            output_dir: Output directory for organized images
            categories: List of category names
            batch_size: Number of images to process at once
            
        Returns:
            Dictionary with classification results
        """
        return self.classifier.classify_batch(
            input_dir=input_dir,
            output_dir=output_dir,
            categories=categories,
            batch_size=batch_size
        )
    
    def extract_text(
        self,
        input_dir: Union[str, Path],
        languages: List[str] = None,
        output_format: str = "dict"
    ) -> Union[Dict, str]:
        """
        Extract text from images using OCR
        
        Args:
            input_dir: Input directory containing images
            languages: List of language codes (e.g., ['zh', 'en'])
            output_format: Output format ('dict', 'json', 'txt')
            
        Returns:
            Extracted text in specified format
        """
        return self.ocr.extract_batch(
            input_dir=input_dir,
            languages=languages or ["zh", "en"],
            output_format=output_format
        )
    
    def smart_rename(
        self,
        input_dir: Union[str, Path],
        template: str = "{date}_{description}_{index}",
        max_length: int = 50,
        dry_run: bool = False
    ) -> List[Dict]:
        """
        Rename images based on their content
        
        Args:
            input_dir: Input directory containing images
            template: Naming template with placeholders
            max_length: Maximum filename length
            dry_run: If True, only show what would be renamed
            
        Returns:
            List of rename operations
        """
        return self.classifier.smart_rename(
            input_dir=input_dir,
            template=template,
            max_length=max_length,
            dry_run=dry_run
        )
    
    def find_duplicates(
        self,
        input_dir: Union[str, Path],
        similarity_threshold: float = 0.95,
        action: str = "report"
    ) -> Dict:
        """
        Find duplicate or similar images
        
        Args:
            input_dir: Input directory containing images
            similarity_threshold: Similarity threshold (0-1)
            action: What to do with duplicates ('report', 'move', 'delete')
            
        Returns:
            Dictionary with duplicate groups
        """
        return self.deduplicator.find_duplicates(
            input_dir=input_dir,
            similarity_threshold=similarity_threshold,
            action=action
        )
    
    def compress_images(
        self,
        input_dir: Union[str, Path],
        output_dir: Union[str, Path],
        quality: int = 85,
        target_size: Optional[int] = None,
        format: str = "jpeg"
    ) -> Dict:
        """
        Batch compress images
        
        Args:
            input_dir: Input directory containing images
            output_dir: Output directory for compressed images
            quality: JPEG quality (1-100)
            target_size: Target file size in KB (optional)
            format: Output format (jpeg, png, webp)
            
        Returns:
            Compression statistics
        """
        return self.compressor.compress_batch(
            input_dir=input_dir,
            output_dir=output_dir,
            quality=quality,
            target_size=target_size,
            format=format
        )
