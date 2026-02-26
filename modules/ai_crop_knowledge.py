"""
AI-powered crop knowledge service.
Uses LLM to provide crop information when not available in static database.
"""
from typing import Dict, Any, Optional
import json
from modules.llm_service import call_llm


def get_ai_crop_knowledge(crop: str, location: Optional[str] = None) -> Dict[str, Any]:
    """
    Get crop knowledge using AI when not available in static database.
    
    Args:
        crop: Crop name
        location: Optional location for region-specific information
    
    Returns:
        Dictionary with crop information
    """
    try:
        prompt = _build_crop_knowledge_prompt(crop, location)
        response = call_llm(prompt)
        
        # Parse JSON response
        crop_data = json.loads(response)
        
        # Add metadata
        crop_data["crop"] = crop
        crop_data["source"] = "ai_generated"
        crop_data["available"] = True
        
        return crop_data
        
    except json.JSONDecodeError:
        # If JSON parsing fails, return structured error
        return {
            "crop": crop,
            "available": False,
            "source": "ai_generated",
            "error": "Failed to parse AI response",
            "raw_response": response if 'response' in locals() else None
        }
    except Exception as e:
        return {
            "crop": crop,
            "available": False,
            "source": "ai_generated",
            "error": f"AI knowledge retrieval failed: {str(e)}"
        }


def _build_crop_knowledge_prompt(crop: str, location: Optional[str] = None) -> str:
    """
    Build prompt for AI crop knowledge extraction.
    
    Args:
        crop: Crop name
        location: Optional location
    
    Returns:
        Formatted prompt string
    """
    location_context = f" in {location}" if location else ""
    
    prompt = f"""Provide comprehensive agricultural information about {crop}{location_context}.

Return ONLY valid JSON with this exact structure:
{{
    "season": "Growing season (e.g., Kharif June-November, Rabi October-March)",
    "water_requirement": "high/moderate/low",
    "temperature_range": "Optimal temperature range in Celsius",
    "price_range": "Typical market price range",
    "demand": "high/moderate/low",
    "common_pests": ["list", "of", "common", "pests"],
    "common_diseases": ["list", "of", "common", "diseases"],
    "soil_type": "Preferred soil type",
    "growth_duration": "Time from planting to harvest",
    "yield_per_acre": "Typical yield per acre"
}}

Focus on information relevant to Indian agriculture. Be specific and practical.
Return ONLY the JSON, no additional text."""

    return prompt


def enrich_crop_knowledge(
    static_data: Dict[str, Any],
    crop: str,
    location: Optional[str] = None,
    use_ai: bool = True
) -> Dict[str, Any]:
    """
    Enrich static crop knowledge with AI-generated insights.
    
    Args:
        static_data: Existing crop data from database
        crop: Crop name
        location: Optional location
        use_ai: Whether to use AI enrichment
    
    Returns:
        Enriched crop knowledge dictionary
    """
    if not use_ai or not static_data.get("available"):
        return static_data
    
    try:
        # Build enrichment prompt
        prompt = f"""Given this existing crop information for {crop}:
{json.dumps(static_data, indent=2)}

Provide additional insights and recommendations specific to {location if location else 'general cultivation'}.

Return ONLY valid JSON with this structure:
{{
    "best_practices": ["list", "of", "best", "practices"],
    "risk_factors": ["list", "of", "risk", "factors"],
    "fertilizer_recommendations": "Fertilizer guidance",
    "irrigation_tips": "Irrigation best practices",
    "harvest_indicators": "Signs crop is ready for harvest",
    "storage_tips": "Post-harvest storage recommendations"
}}

Return ONLY the JSON, no additional text."""

        response = call_llm(prompt)
        enrichment = json.loads(response)
        
        # Merge enrichment with static data
        enriched_data = {**static_data, **enrichment}
        enriched_data["enriched"] = True
        enriched_data["source"] = "static_with_ai_enrichment"
        
        return enriched_data
        
    except Exception as e:
        # Return original data if enrichment fails
        static_data["enrichment_error"] = str(e)
        return static_data


def get_crop_recommendations(
    crop: str,
    context: Dict[str, Any],
    weather: Dict[str, Any],
    market: Dict[str, Any]
) -> Dict[str, Any]:
    """
    Get AI-powered crop-specific recommendations based on context.
    
    Args:
        crop: Crop name
        context: User context (entities, responses)
        weather: Weather data
        market: Market data
    
    Returns:
        Dictionary with recommendations
    """
    try:
        prompt = f"""As an agricultural expert, provide specific recommendations for {crop} cultivation.

Context:
- Crop: {crop}
- Irrigation: {context.get('irrigation_status', 'unknown')}
- Financial situation: {context.get('financial_dependency', 'unknown')}
- Market dependency: {context.get('market_dependency', 'unknown')}

Weather:
- Temperature: {weather.get('temperature', 'N/A')}°C
- Humidity: {weather.get('humidity', 'N/A')}%
- Conditions: {weather.get('conditions', 'N/A')}

Market:
- Demand: {market.get('demand', 'N/A')}
- Price: {market.get('price_range', 'N/A')}

Provide actionable recommendations in JSON format:
{{
    "immediate_actions": ["action1", "action2", "action3"],
    "short_term_strategies": ["strategy1", "strategy2"],
    "long_term_planning": ["plan1", "plan2"],
    "cost_optimization": ["tip1", "tip2"],
    "risk_mitigation": ["measure1", "measure2"]
}}

Return ONLY the JSON, no additional text."""

        response = call_llm(prompt)
        recommendations = json.loads(response)
        recommendations["source"] = "ai_generated"
        
        return recommendations
        
    except Exception as e:
        return {
            "error": f"Failed to generate recommendations: {str(e)}",
            "source": "ai_generated"
        }


def validate_crop_suitability(
    crop: str,
    location: str,
    season: str,
    soil_type: Optional[str] = None
) -> Dict[str, Any]:
    """
    Use AI to validate if crop is suitable for given conditions.
    
    Args:
        crop: Crop name
        location: Location name
        season: Current season/month
        soil_type: Optional soil type
    
    Returns:
        Suitability assessment dictionary
    """
    try:
        soil_context = f"\n- Soil type: {soil_type}" if soil_type else ""
        
        prompt = f"""Assess the suitability of growing {crop} with these conditions:
- Location: {location}
- Season/Month: {season}{soil_context}

Provide assessment in JSON format:
{{
    "suitable": true/false,
    "suitability_score": 0-10,
    "reasons": ["reason1", "reason2"],
    "concerns": ["concern1", "concern2"],
    "alternatives": ["alternative_crop1", "alternative_crop2"],
    "modifications_needed": ["modification1", "modification2"]
}}

Return ONLY the JSON, no additional text."""

        response = call_llm(prompt)
        assessment = json.loads(response)
        assessment["crop"] = crop
        assessment["location"] = location
        assessment["source"] = "ai_generated"
        
        return assessment
        
    except Exception as e:
        return {
            "crop": crop,
            "location": location,
            "error": f"Suitability assessment failed: {str(e)}",
            "source": "ai_generated"
        }
