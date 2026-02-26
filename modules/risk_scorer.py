"""
Risk scoring module.
Calculates risk scores for identified categories.
"""
from typing import Dict, Any
from modules.ingestion import DecisionContext


def adjust_risk_score(base_score: int, context: Dict[str, Any], weather: Dict[str, Any]) -> int:
    """
    Apply deterministic risk adjustments to base score.
    
    Args:
        base_score: Initial risk score (1-10)
        context: Context dictionary with entities
        weather: Weather data dictionary
    
    Returns:
        Adjusted risk score capped between 1 and 10
    """
    # Validate base score
    if not isinstance(base_score, int):
        base_score = int(base_score)
    
    score = base_score
    
    # Weather-based adjustments
    if weather and not weather.get("error"):
        temp = weather.get("temperature")
        humidity = weather.get("humidity")
        precipitation = weather.get("precipitation", 0)
        
        # Temperature adjustments
        if temp is not None:
            if temp > 40:
                score += 3  # Extreme heat
            elif temp > 35:
                score += 2  # High heat
            elif temp < 5:
                score += 3  # Extreme cold
            elif temp < 10:
                score += 2  # Cold stress
        
        # Humidity adjustments
        if humidity is not None:
            if humidity > 85:
                score += 2  # Very high humidity (disease risk)
            elif humidity > 80:
                score += 1  # High humidity
            elif humidity < 25:
                score += 2  # Very low humidity (drought stress)
            elif humidity < 30:
                score += 1  # Low humidity
        
        # Precipitation adjustments
        if precipitation > 50:
            score += 2  # Heavy rain risk
        elif precipitation > 20:
            score += 1  # Moderate rain
    
    # Context-based adjustments
    if context:
        # Irrigation status
        irrigation = context.get("irrigation_status", "unknown")
        if irrigation == "no":
            score += 2  # No irrigation increases risk
        elif irrigation == "unknown":
            score += 1  # Uncertainty adds risk
        
        # Market dependency
        market_dep = context.get("market_dependency", "unknown")
        if market_dep == "high":
            score += 2  # High market exposure
        elif market_dep == "medium":
            score += 1
        
        # Financial dependency
        financial_dep = context.get("financial_dependency", "unknown")
        if financial_dep == "high":
            score += 2  # High debt risk
        elif financial_dep == "medium":
            score += 1
        
        # Missing critical information
        critical_fields = ["crop", "month", "location"]
        missing_count = sum(1 for field in critical_fields 
                          if not context.get(field) or context.get(field) == "unknown")
        score += missing_count  # Add 1 point per missing critical field
    
    # Cap score between 1 and 10
    score = max(1, min(10, score))
    
    return score


def calculate_risk_scores(context: DecisionContext) -> DecisionContext:
    """
    Calculate risk scores for each category.
    
    Args:
        context: Decision context with risk categories
    
    Returns:
        Updated context with risk scores
    """
    scores = {}
    
    for category in context.risk_categories:
        score = _calculate_category_score(category, context)
        scores[category] = score
    
    context.risk_scores = scores
    return context


def _calculate_category_score(category: str, context: DecisionContext) -> float:
    """
    Calculate score for specific risk category.
    
    Args:
        category: Risk category name
        context: Decision context
    
    Returns:
        Risk score (0.0 to 1.0)
    """
    base_score = 0.5
    
    # Weather-based scoring
    if context.weather_data and not context.weather_data.get("mock"):
        temp = context.weather_data.get("temperature", 25)
        humidity = context.weather_data.get("humidity", 50)
        
        if category == "heat_stress" and temp > 35:
            base_score = min(0.3 + (temp - 35) * 0.05, 1.0)
        elif category == "cold_damage" and temp < 10:
            base_score = min(0.3 + (10 - temp) * 0.05, 1.0)
        elif category == "fungal_disease" and humidity > 80:
            base_score = min(0.4 + (humidity - 80) * 0.02, 1.0)
        elif category == "drought_stress" and humidity < 30:
            base_score = min(0.4 + (30 - humidity) * 0.02, 1.0)
    
    # Market-based scoring
    if category == "market_risk" and context.market_data:
        demand = context.market_data.get("demand", "").lower()
        if demand == "low":
            base_score = 0.7
        elif demand == "declining":
            base_score = 0.6
    
    return round(base_score, 2)
