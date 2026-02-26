"""
Language service for multilingual support.
Handles translation and language detection.
Architected for future AWS Translate integration.
"""
from typing import Optional, Dict, Any
from config import Config
import re


def detect_language(text: str) -> str:
    """
    Detect language from text using unicode range analysis.
    
    Args:
        text: Input text to analyze
    
    Returns:
        Language code (en, ta, hi)
    
    Notes:
        - Uses unicode range heuristics for Indian languages
        - Future: Can integrate AWS Comprehend for better detection
    """
    if not text or not isinstance(text, str):
        return Config.DEFAULT_LANGUAGE
    
    # Count characters in different unicode ranges
    tamil_chars = sum(1 for char in text if '\u0B80' <= char <= '\u0BFF')
    hindi_chars = sum(1 for char in text if '\u0900' <= char <= '\u097F')
    total_chars = len(text.strip())
    
    if total_chars == 0:
        return Config.DEFAULT_LANGUAGE
    
    # If >30% of characters are in a specific script, classify as that language
    tamil_ratio = tamil_chars / total_chars
    hindi_ratio = hindi_chars / total_chars
    
    if tamil_ratio > 0.3:
        return "ta"
    elif hindi_ratio > 0.3:
        return "hi"
    
    return "en"


def translate_to_english(text: str, source_lang: Optional[str] = None) -> str:
    """
    Translate text to English.
    
    Args:
        text: Text to translate
        source_lang: Source language code (auto-detected if None)
    
    Returns:
        Translated English text
    
    Notes:
        - Currently returns original text (passthrough)
        - Future: Integrate AWS Translate API
        - Architecture ready for translation service injection
    """
    if not text or not isinstance(text, str):
        return ""
    
    # Auto-detect source language if not provided
    if source_lang is None:
        source_lang = detect_language(text)
    
    # If already English, return as-is
    if source_lang == "en":
        return text
    
    # Future AWS Translate integration point
    # return _translate_via_aws(text, source_lang, "en")
    
    # Current: Passthrough (no translation)
    return text


def translate_from_english(text: str, target_lang: str) -> str:
    """
    Translate English text to target language.
    
    Args:
        text: English text to translate
        target_lang: Target language code (ta, hi, en)
    
    Returns:
        Translated text in target language
    
    Notes:
        - Currently returns original text (passthrough)
        - Future: Integrate AWS Translate API
        - Architecture ready for translation service injection
    """
    if not text or not isinstance(text, str):
        return ""
    
    # Validate target language
    if target_lang not in Config.SUPPORTED_LANGUAGES:
        target_lang = Config.DEFAULT_LANGUAGE
    
    # If target is English, return as-is
    if target_lang == "en":
        return text
    
    # Future AWS Translate integration point
    # return _translate_via_aws(text, "en", target_lang)
    
    # Current: Passthrough (no translation)
    return text


def _translate_via_aws(
    text: str,
    source_lang: str,
    target_lang: str
) -> str:
    """
    Translate text using AWS Translate service.
    
    Args:
        text: Text to translate
        source_lang: Source language code
        target_lang: Target language code
    
    Returns:
        Translated text
    
    Notes:
        - Placeholder for future AWS Translate integration
        - Will require AWS credentials and boto3
        - Error handling for API failures
    """
    # Future implementation:
    # import boto3
    # 
    # try:
    #     translate_client = boto3.client('translate', region_name='us-east-1')
    #     
    #     # Map internal codes to AWS Translate codes
    #     lang_map = {"en": "en", "ta": "ta", "hi": "hi"}
    #     
    #     response = translate_client.translate_text(
    #         Text=text,
    #         SourceLanguageCode=lang_map.get(source_lang, "en"),
    #         TargetLanguageCode=lang_map.get(target_lang, "en")
    #     )
    #     
    #     return response['TranslatedText']
    # 
    # except Exception as e:
    #     # Log error and return original text as fallback
    #     print(f"Translation error: {e}")
    #     return text
    
    return text


def validate_language(language: str) -> str:
    """
    Validate and normalize language code.
    
    Args:
        language: Language code
    
    Returns:
        Validated language code
    """
    if language in Config.SUPPORTED_LANGUAGES:
        return language
    return Config.DEFAULT_LANGUAGE


def get_language_name(code: str) -> str:
    """
    Get full language name from code.
    
    Args:
        code: Language code
    
    Returns:
        Language name
    """
    names = {
        "en": "English",
        "ta": "Tamil (தமிழ்)",
        "hi": "Hindi (हिन्दी)"
    }
    return names.get(code, "English")


def get_translation_config() -> Dict[str, Any]:
    """
    Get translation service configuration.
    
    Returns:
        Configuration dictionary for translation service
    
    Notes:
        - Centralizes translation service settings
        - Makes it easy to switch between providers
        - Can add API keys, endpoints, etc.
    """
    return {
        "provider": "passthrough",  # Future: "aws_translate", "google_translate"
        "supported_languages": Config.SUPPORTED_LANGUAGES,
        "default_language": Config.DEFAULT_LANGUAGE,
        "fallback_enabled": True,
        "cache_translations": False  # Future: Enable caching for performance
    }
