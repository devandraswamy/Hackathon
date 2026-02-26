"""
Configuration module for Mun-Echarikkai system.
Centralizes all configuration settings.
"""
import os
from typing import Optional


class Config:
    """Application configuration."""
    
    # Database
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "postgresql://postgres:postgres@localhost:5432/mun_echarikkai"
    )
    
    # API Keys
    OPENAI_API_KEY: Optional[str] = os.getenv("OPENAI_API_KEY")
    WEATHER_API_KEY: Optional[str] = os.getenv("WEATHER_API_KEY")
    
    # LLM Settings - Ollama
    OLLAMA_ENDPOINT: str = os.getenv("OLLAMA_ENDPOINT", "http://localhost:11434/api/generate")
    OLLAMA_MODEL: str = os.getenv("OLLAMA_MODEL", "llama2")
    LLM_TEMPERATURE: float = float(os.getenv("LLM_TEMPERATURE", "0.7"))
    LLM_MAX_TOKENS: int = int(os.getenv("LLM_MAX_TOKENS", "1500"))
    LLM_TIMEOUT: int = int(os.getenv("LLM_TIMEOUT", "60"))
    
    # Legacy LLM Settings (OpenAI)
    LLM_MODEL: str = "gpt-4"
    
    # Data paths
    CROP_KNOWLEDGE_PATH: str = "data/crop_knowledge.json"
    
    # AI Features
    USE_AI_CROP_KNOWLEDGE: bool = os.getenv("USE_AI_CROP_KNOWLEDGE", "true").lower() == "true"
    
    # Language settings
    SUPPORTED_LANGUAGES: list[str] = ["en", "ta", "hi"]
    DEFAULT_LANGUAGE: str = "en"
