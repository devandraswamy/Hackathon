"""
Prompt construction module.
Builds structured prompts for LLM interactions.
"""
from typing import Dict, Any, List


def build_prompt(
    context: Dict[str, Any],
    weather: Dict[str, Any],
    market: Dict[str, Any],
    categories: List[str],
    original_text: str
) -> str:
    """
    Construct robust structured reasoning prompt for risk assessment.
    
    Args:
        context: Extracted entities and context data
        weather: Weather data dictionary
        market: Market data dictionary
        categories: List of identified risk categories
        original_text: Original user query text
    
    Returns:
        Formatted prompt string with strict output format requirements
    """
    prompt_parts = []
    
    # Header
    prompt_parts.append("# AGRICULTURAL RISK ASSESSMENT TASK")
    prompt_parts.append("")
    prompt_parts.append("You are an expert agricultural risk analyst. Analyze the following information and provide a comprehensive risk assessment with actionable recommendations.")
    prompt_parts.append("")
    
    # Original Query
    prompt_parts.append("## ORIGINAL QUERY")
    prompt_parts.append(f"{original_text}")
    prompt_parts.append("")
    
    # Context Section
    prompt_parts.append("## EXTRACTED CONTEXT")
    if context:
        for key, value in context.items():
            if value and value != "unknown":
                prompt_parts.append(f"- {key.replace('_', ' ').title()}: {value}")
    else:
        prompt_parts.append("- No context data available")
    prompt_parts.append("")
    
    # Weather Section
    prompt_parts.append("## WEATHER CONDITIONS")
    if weather and not weather.get("error"):
        if "temperature" in weather:
            prompt_parts.append(f"- Temperature: {weather['temperature']}°C")
        if "humidity" in weather:
            prompt_parts.append(f"- Humidity: {weather['humidity']}%")
        if "conditions" in weather:
            prompt_parts.append(f"- Conditions: {weather['conditions']}")
        if "wind_speed" in weather:
            prompt_parts.append(f"- Wind Speed: {weather['wind_speed']} km/h")
        if "precipitation" in weather:
            prompt_parts.append(f"- Precipitation: {weather['precipitation']} mm")
    else:
        error_msg = weather.get("error", "Weather data unavailable")
        prompt_parts.append(f"- {error_msg}")
    prompt_parts.append("")
    
    # Market Section
    prompt_parts.append("## MARKET INFORMATION")
    if market and market.get("available"):
        if "season" in market:
            prompt_parts.append(f"- Season: {market['season']}")
        if "price_range" in market:
            prompt_parts.append(f"- Price Range: {market['price_range']}")
        if "demand" in market:
            prompt_parts.append(f"- Demand: {market['demand']}")
        if "water_requirement" in market:
            prompt_parts.append(f"- Water Requirement: {market['water_requirement']}")
        if "temperature_range" in market:
            prompt_parts.append(f"- Optimal Temperature: {market['temperature_range']}")
        if "common_pests" in market and market["common_pests"]:
            prompt_parts.append(f"- Common Pests: {', '.join(market['common_pests'])}")
        if "common_diseases" in market and market["common_diseases"]:
            prompt_parts.append(f"- Common Diseases: {', '.join(market['common_diseases'])}")
    else:
        error_msg = market.get("error", "Market data unavailable")
        prompt_parts.append(f"- {error_msg}")
    prompt_parts.append("")
    
    # Risk Categories Section
    prompt_parts.append("## IDENTIFIED RISK CATEGORIES")
    if categories:
        for category in categories:
            prompt_parts.append(f"- {category.replace('_', ' ').title()}")
    else:
        prompt_parts.append("- No specific risks identified")
    prompt_parts.append("")
    
    # Instructions Section
    prompt_parts.append("## INSTRUCTIONS")
    prompt_parts.append("Provide a comprehensive risk assessment following this STRICT OUTPUT FORMAT:")
    prompt_parts.append("")
    prompt_parts.append("### RISK ANALYSIS")
    prompt_parts.append("For each identified risk category, provide:")
    prompt_parts.append("1. Risk description and severity (Low/Medium/High/Critical)")
    prompt_parts.append("2. Contributing factors from weather, market, and context data")
    prompt_parts.append("3. Potential impact on cultivation")
    prompt_parts.append("")
    prompt_parts.append("### RECOMMENDATIONS")
    prompt_parts.append("Provide 3-5 specific, actionable recommendations:")
    prompt_parts.append("1. Immediate actions (next 1-7 days)")
    prompt_parts.append("2. Short-term strategies (1-4 weeks)")
    prompt_parts.append("3. Long-term planning (season-level)")
    prompt_parts.append("")
    prompt_parts.append("### MITIGATION STRATEGIES")
    prompt_parts.append("For each major risk, suggest:")
    prompt_parts.append("- Preventive measures")
    prompt_parts.append("- Contingency plans")
    prompt_parts.append("- Resource requirements")
    prompt_parts.append("")
    prompt_parts.append("### DECISION GUIDANCE")
    prompt_parts.append("Provide clear guidance on:")
    prompt_parts.append("- Whether to proceed with the plan (Yes/No/Conditional)")
    prompt_parts.append("- Key conditions or modifications needed")
    prompt_parts.append("- Alternative options if risks are too high")
    prompt_parts.append("")
    prompt_parts.append("Keep recommendations practical, specific, and culturally appropriate for rural Indian farmers.")
    
    return "\n".join(prompt_parts)


def build_entity_extraction_prompt(query: str, language: str) -> str:
    """
    Build prompt for entity extraction.
    
    Args:
        query: User query text
        language: Language code
    
    Returns:
        Formatted prompt string
    """
    return f"""Extract structured entities from this agricultural query.
Return JSON with: crop, location, season, concern, land_size, budget.

Query: {query}
Language: {language}

Return only valid JSON."""


def build_question_generation_prompt(entities: Dict[str, Any], language: str) -> str:
    """
    Build prompt for generating clarifying questions.
    
    Args:
        entities: Extracted entities
        language: Language code
    
    Returns:
        Formatted prompt string
    """
    return f"""Based on these extracted entities, generate 3-5 clarifying questions
to gather missing critical information for agricultural risk assessment.

Entities: {entities}
Language: {language}

Return questions as JSON array."""


def build_risk_assessment_prompt(
    entities: Dict[str, Any],
    responses: Dict[str, str],
    weather_data: Dict[str, Any],
    market_data: Dict[str, Any],
    language: str
) -> str:
    """
    Build comprehensive risk assessment prompt.
    
    Args:
        entities: Extracted entities
        responses: User responses to questions
        weather_data: Weather information
        market_data: Market information
        language: Language code
    
    Returns:
        Formatted prompt string
    """
    return f"""Provide comprehensive agricultural risk assessment and recommendations.

Entities: {entities}
User Responses: {responses}
Weather Data: {weather_data}
Market Data: {market_data}
Language: {language}

Analyze risks and provide actionable recommendations."""
