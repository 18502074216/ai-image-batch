"""
AI Image Batch Processor

AI-powered batch image processing tool with smart classification, 
OCR, and content analysis.
"""

__version__ = "0.1.0"
__author__ = "18502074216"
__license__ = "MIT"

from .processor import ImageProcessor
from .classifier import ImageClassifier
from .ocr import OCRExtractor
from .deduplicator import ImageDeduplicator
from .compressor import ImageCompressor

__all__ = [
    "ImageProcessor",
    "ImageClassifier",
    "OCRExtractor",
    "ImageDeduplicator",
    "ImageCompressor",
]
