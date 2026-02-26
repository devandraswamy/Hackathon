"""
Risk categorization module.
Identifies and categorizes different types of agricultural risks.
"""
from typing import List, Dict, Any
from modules.ingestion import DecisionContext


def categorize_risks(context: Dict[str, Any]) -> List[str]:
    """
    Map structured context to risk categories.
    
    Args:
        context: Dictionary containing entities, weather_data, market_data, etc.
    
    Returns:
        List of risk category names:
        - weather_risk
        - resource_risk
        - market_risk
        - financial_risk
        - operational_risk
    """
    risks = []
    
    # Weather Risk
    if _has_weather_risk(context):
        risks.append("weather_risk")
    
    # Resource Risk
    if _has_resource_risk(context):
        risks.append("resource_risk")
    
    # Market Risk
    if _has_market_risk(context):
        risks.append("market_risk")
    
    # Financial Risk
    if _has_financial_risk(context):
        risks.append("financial_risk")
    
    # Operational Risk
    if _has_operational_risk(context):
        risks.append("operational_risk")
    
    return risks if risks else ["general_risk"]


def _has_weather_risk(context: Dict[str, Any]) -> bool:
    """Check if weather-related risks exist."""
    weather_data = context.get("weather_data", {})
    
    if not weather_data or weather_data.get("error"):
        return False
    
    temp = weather_data.get("temperature", 25)
    humidity = weather_data.get("humidity", 50)
    
    # Extreme temperature
    if temp > 35 or temp < 10:
        return True
    
    # Extreme humidity
    if humidity > 80 or humidity < 30:
        return True
    
    # Check for adverse conditions
    conditions = weather_data.get("conditions", "").lower()
    adverse_conditions = ["storm", "heavy rain", "cyclone", "drought", "hail"]
    if any(cond in conditions for cond in adverse_conditions):
        return True
    
    return False


def _has_resource_risk(context: Dict[str, Any]) -> bool:
    """Check if resource-related risks exist."""
    entities = context.get("entities", {})
    
    # No irrigation or rainfed
    irrigation = entities.get("irrigation_status", "unknown")
    if irrigation == "no":
        return True
    
    # Unknown irrigation status is also a risk
    if irrigation == "unknown":
        return True
    
    # Check for water-related concerns in responses
    responses = context.get("user_responses", {})
    for response in responses.values():
        if isinstance(response, str):
            response_lower = response.lower()
            if any(keyword in response_lower for keyword in ["water", "irrigation", "shortage", "scarcity"]):
                return True
    
    return False


def _has_market_risk(context: Dict[str, Any]) -> bool:
    """Check if market-related risks exist."""
    entities = context.get("entities", {})
    market_data = context.get("market_data", {})
    
    # High market dependency
    market_dep = entities.get("market_dependency", "unknown")
    if market_dep == "high":
        return True
    
    # Low or declining demand
    demand = market_data.get("demand", "").lower()
    if demand in ["low", "declining", "poor"]:
        return True
    
    # Check for market concerns in responses
    responses = context.get("user_responses", {})
    for response in responses.values():
        if isinstance(response, str):
            response_lower = response.lower()
            if any(keyword in response_lower for keyword in ["market", "price", "sell", "buyer", "demand"]):
                return True
    
    return False


def _has_financial_risk(context: Dict[str, Any]) -> bool:
    """Check if financial-related risks exist."""
    entities = context.get("entities", {})
    
    # High financial dependency (loans/credit)
    financial_dep = entities.get("financial_dependency", "unknown")
    if financial_dep in ["high", "medium"]:
        return True
    
    # Check for financial concerns in responses
    responses = context.get("user_responses", {})
    for response in responses.values():
        if isinstance(response, str):
            response_lower = response.lower()
            if any(keyword in response_lower for keyword in ["loan", "credit", "debt", "money", "cost", "expensive"]):
                return True
    
    return False


def _has_operational_risk(context: Dict[str, Any]) -> bool:
    """Check if operational-related risks exist."""
    entities = context.get("entities", {})
    
    # Missing critical information
    critical_fields = ["crop", "month", "location"]
    for field in critical_fields:
        value = entities.get(field)
        if value is None or value == "" or value == "unknown":
            return True
    
    # Check for operational concerns in responses
    responses = context.get("user_responses", {})
    for response in responses.values():
        if isinstance(response, str):
            response_lower = response.lower()
            if any(keyword in response_lower for keyword in ["labor", "labour", "equipment", "machinery", "pest", "disease", "skill"]):
                return True
    
    return False


def categorize_risks_context(context: DecisionContext) -> DecisionContext:
    """
    Categorize risks based on DecisionContext object.
    
    Args:
        context: Decision context with all gathered data
    
    Returns:
        Updated context with risk categories
    """
    # Convert DecisionContext to dictionary for processing
    context_dict = {
        "entities": context.entities,
        "weather_data": context.weather_data,
        "market_data": context.market_data,
        "user_responses": context.user_responses
    }
    
    # Get risk categories
    categories = categorize_risks(context_dict)
    
    # Update context
    context.risk_categories = categories
    return context
