"""
User input ingestion and validation module.
Handles raw user queries and prepares them for processing.
"""
from typing import Dict, Any
from dataclasses import dataclass
import unicodedata
import re


@dataclass
class DecisionContext:
    """Central data structure for decision-making process."""
    
    raw_query: str
    language: str = "en"
    entities: Dict[str, Any] = None
    questions: list[str] = None
    user_responses: Dict[str, str] = None
    weather_data: Dict[str, Any] = None
    market_data: Dict[str, Any] = None
    risk_categories: list[str] = None
    risk_scores: Dict[str, float] = None
    final_recommendation: str = ""
    
    def __post_init__(self):
        """Initialize mutable defaults."""
        if self.entities is None:
            self.entities = {}
        if self.questions is None:
            self.questions = []
        if self.user_responses is None:
            self.user_responses = {}
        if self.weather_data is None:
            self.weather_data = {}
        if self.market_data is None:
            self.market_data = {}
        if self.risk_categories is None:
            self.risk_categories = []
        if self.risk_scores is None:
            self.risk_scores = {}


def normalize_input(input_type: str, input_data: str) -> str:
    """
    Normalize and validate user input.
    
    Args:
        input_type: Type of input (text, query, response)
        input_data: Raw input data string
    
    Returns:
        Normalized input string
    
    Raises:
        ValueError: If input_type is unsupported or input_data is invalid
    """
    # Validate input type
    supported_types = ["text", "query", "response"]
    if input_type not in supported_types:
        raise ValueError(
            f"Unsupported input type: '{input_type}'. "
            f"Supported types: {', '.join(supported_types)}"
        )
    
    # Validate input data
    if not isinstance(input_data, str):
        raise ValueError("input_data must be a string")
    
    if not input_data or not input_data.strip():
        raise ValueError("input_data cannot be empty")
    
    # Lowercase text
    normalized = input_data.lower()
    
    # Unicode normalization (NFC form - canonical composition)
    normalized = unicodedata.normalize("NFC", normalized)
    
    # Remove extra whitespace
    # Replace multiple spaces with single space
    normalized = re.sub(r'\s+', ' ', normalized)
    
    # Strip leading/trailing whitespace
    normalized = normalized.strip()
    
    return normalized


def ingest_query(raw_query: str, language: str = "en") -> DecisionContext:
    """
    Ingest and validate user query.
    
    Args:
        raw_query: Raw user input text
        language: Language code (en, ta, hi)
    
    Returns:
        DecisionContext object initialized with query
    """
    if not raw_query or not raw_query.strip():
        raise ValueError("Query cannot be empty")
    
    return DecisionContext(
        raw_query=raw_query.strip(),
        language=language
    )
