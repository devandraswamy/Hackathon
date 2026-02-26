"""
Entity extraction module.
Extracts structured information from user queries.
"""
from typing import Dict, Any
import json
import re
from modules.ingestion import DecisionContext
from modules.llm_service import call_llm
from modules.prompt_builder import build_entity_extraction_prompt


def extract_entities(plan_text: str) -> Dict[str, Any]:
    """
    Extract entities from plan text using rule-based keyword detection.
    
    Args:
        plan_text: Input text describing agricultural plan
    
    Returns:
        Dictionary with extracted entities:
        - crop: Detected crop name or None
        - month: Detected month or None
        - irrigation_status: yes/no/unknown
        - market_dependency: high/medium/low/unknown
        - financial_dependency: high/medium/low/unknown
        - location: Detected location or None
    """
    text_lower = plan_text.lower()
    
    # Extract crop
    crop = _extract_crop(text_lower)
    
    # Extract month
    month = _extract_month(text_lower)
    
    # Extract irrigation status
    irrigation_status = _extract_irrigation_status(text_lower)
    
    # Extract market dependency
    market_dependency = _extract_market_dependency(text_lower)
    
    # Extract financial dependency
    financial_dependency = _extract_financial_dependency(text_lower)
    
    # Extract location
    location = _extract_location(text_lower)
    
    return {
        "crop": crop,
        "month": month,
        "irrigation_status": irrigation_status,
        "market_dependency": market_dependency,
        "financial_dependency": financial_dependency,
        "location": location
    }


def _extract_crop(text: str) -> str | None:
    """Extract crop name from text."""
    crops = [
        "rice", "wheat", "cotton", "sugarcane", "tomato", "potato",
        "onion", "maize", "corn", "soybean", "groundnut", "peanut",
        "chickpea", "lentil", "millet", "sorghum", "barley", "tea",
        "coffee", "rubber", "coconut", "banana", "mango", "papaya"
    ]
    
    for crop in crops:
        if crop in text:
            return crop
    
    return None


def _extract_month(text: str) -> str | None:
    """Extract month from text."""
    months = [
        "january", "february", "march", "april", "may", "june",
        "july", "august", "september", "october", "november", "december",
        "jan", "feb", "mar", "apr", "may", "jun",
        "jul", "aug", "sep", "oct", "nov", "dec"
    ]
    
    for month in months:
        if month in text:
            return month
    
    return None


def _extract_irrigation_status(text: str) -> str:
    """Extract irrigation status from text."""
    yes_keywords = ["irrigated", "irrigation", "water supply", "drip", "sprinkler"]
    no_keywords = ["rainfed", "rain-fed", "no irrigation", "without irrigation", "dry land"]
    
    for keyword in yes_keywords:
        if keyword in text:
            return "yes"
    
    for keyword in no_keywords:
        if keyword in text:
            return "no"
    
    return "unknown"


def _extract_market_dependency(text: str) -> str:
    """Extract market dependency level from text."""
    high_keywords = ["commercial", "export", "market", "sell all", "cash crop"]
    low_keywords = ["subsistence", "self consumption", "home use", "family"]
    medium_keywords = ["partial", "some market", "mixed"]
    
    for keyword in high_keywords:
        if keyword in text:
            return "high"
    
    for keyword in low_keywords:
        if keyword in text:
            return "low"
    
    for keyword in medium_keywords:
        if keyword in text:
            return "medium"
    
    return "unknown"


def _extract_financial_dependency(text: str) -> str:
    """Extract financial dependency level from text."""
    high_keywords = ["loan", "credit", "debt", "borrowed", "bank", "moneylender"]
    low_keywords = ["own funds", "savings", "no loan", "self-financed"]
    medium_keywords = ["partial loan", "some credit"]
    
    for keyword in high_keywords:
        if keyword in text:
            return "high"
    
    for keyword in low_keywords:
        if keyword in text:
            return "low"
    
    for keyword in medium_keywords:
        if keyword in text:
            return "medium"
    
    return "unknown"


def _extract_location(text: str) -> str | None:
    """Extract location from text."""
    # Common Indian locations
    locations = [
        "salem", "chennai", "bangalore", "mumbai", "delhi", "pune",
        "hyderabad", "kolkata", "ahmedabad", "coimbatore", "madurai",
        "trichy", "thanjavur", "erode", "karur", "namakkal",
        "tamil nadu", "karnataka", "maharashtra", "punjab", "haryana",
        "uttar pradesh", "madhya pradesh", "rajasthan", "gujarat"
    ]
    
    for location in locations:
        if location in text:
            return location
    
    # Try to find location patterns like "in <location>" or "near <location>"
    location_pattern = r'(?:in|near|at|from)\s+([a-z]+(?:\s+[a-z]+)?)'
    matches = re.findall(location_pattern, text)
    if matches:
        return matches[0].strip()
    
    return None


def extract_entities_llm(context: DecisionContext) -> DecisionContext:
    """
    Extract entities from user query using LLM.
    
    Args:
        context: Decision context with raw query
    
    Returns:
        Updated context with extracted entities
    """
    prompt = build_entity_extraction_prompt(context.raw_query, context.language)
    response = call_llm(prompt, temperature=0.3)
    
    try:
        entities = json.loads(response)
    except json.JSONDecodeError:
        entities = {"error": "Failed to parse entities"}
    
    context.entities = entities
    return context
