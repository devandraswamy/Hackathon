"""
Market data service abstraction.
Fetches and processes market information.
Integrates AI-powered crop knowledge when static data is unavailable.
"""
from typing import Dict, Any
import json
from pathlib import Path
from config import Config


def get_market_context(crop: str, use_ai: bool = True) -> Dict[str, Any]:
    """
    Get market context for a specific crop from knowledge base.
    Falls back to AI if crop not found in static database.
    
    Args:
        crop: Crop name (case-insensitive)
        use_ai: Whether to use AI fallback for unknown crops
    
    Returns:
        Structured market context dictionary with:
        - crop: Crop name
        - season: Growing season
        - water_requirement: Water needs (high/moderate/low)
        - temperature_range: Optimal temperature range
        - price_range: Market price range
        - demand: Market demand level
        - common_pests: List of common pests
        - common_diseases: List of common diseases
        - available: Boolean indicating if crop data was found
        - source: Data source (static/ai_generated)
        - error: Error message if loading failed
    """
    if not crop or not isinstance(crop, str):
        return {
            "crop": crop,
            "available": False,
            "error": "Invalid crop name: must be a non-empty string"
        }
    
    crop_normalized = crop.lower().strip()
    
    try:
        knowledge_path = Path(Config.CROP_KNOWLEDGE_PATH)
        
        if not knowledge_path.exists():
            if use_ai:
                # Try AI fallback
                from modules.ai_crop_knowledge import get_ai_crop_knowledge
                return get_ai_crop_knowledge(crop)
            
            return {
                "crop": crop,
                "available": False,
                "error": f"Knowledge base not found at {Config.CROP_KNOWLEDGE_PATH}"
            }
        
        with open(knowledge_path, "r", encoding="utf-8") as f:
            knowledge = json.load(f)
        
        crops_data = knowledge.get("crops", {})
        
        if crop_normalized not in crops_data:
            if use_ai:
                # Crop not in static database, use AI
                from modules.ai_crop_knowledge import get_ai_crop_knowledge
                return get_ai_crop_knowledge(crop)
            
            return {
                "crop": crop,
                "available": False,
                "error": f"Crop '{crop}' not found in knowledge base",
                "available_crops": list(crops_data.keys())
            }
        
        crop_info = crops_data[crop_normalized]
        
        return {
            "crop": crop,
            "season": crop_info.get("season", "N/A"),
            "water_requirement": crop_info.get("water_requirement", "unknown"),
            "temperature_range": crop_info.get("temperature_range", "N/A"),
            "price_range": crop_info.get("price_range", "N/A"),
            "demand": crop_info.get("demand", "unknown"),
            "common_pests": crop_info.get("common_pests", []),
            "common_diseases": crop_info.get("common_diseases", []),
            "available": True,
            "source": "static"
        }
        
    except json.JSONDecodeError as e:
        return {
            "crop": crop,
            "available": False,
            "error": f"Failed to parse knowledge base: {str(e)}"
        }
    except IOError as e:
        return {
            "crop": crop,
            "available": False,
            "error": f"Failed to read knowledge base: {str(e)}"
        }
    except Exception as e:
        if use_ai:
            # Try AI fallback on any error
            try:
                from modules.ai_crop_knowledge import get_ai_crop_knowledge
                return get_ai_crop_knowledge(crop)
            except:
                pass
        
        return {
            "crop": crop,
            "available": False,
            "error": f"Unexpected error: {str(e)}"
        }


def fetch_market_data(crop: str, location: str) -> Dict[str, Any]:
    """
    Fetch market data for given crop and location.
    
    Args:
        crop: Crop name
        location: Location name
    
    Returns:
        Market data dictionary
    """
    # In production, this would call external market APIs
    return _get_crop_market_info(crop, location)


def _get_crop_market_info(crop: str, location: str) -> Dict[str, Any]:
    """
    Get crop market information from knowledge base.
    
    Args:
        crop: Crop name
        location: Location name
    
    Returns:
        Market information dictionary
    """
    try:
        knowledge_path = Path("data/crop_knowledge.json")
        if knowledge_path.exists():
            with open(knowledge_path, "r", encoding="utf-8") as f:
                knowledge = json.load(f)
                crop_data = knowledge.get("crops", {}).get(crop.lower(), {})
                return {
                    "crop": crop,
                    "location": location,
                    "price_range": crop_data.get("price_range", "N/A"),
                    "demand": crop_data.get("demand", "moderate"),
                    "season": crop_data.get("season", "N/A")
                }
    except Exception:
        pass
    
    return {
        "crop": crop,
        "location": location,
        "price_range": "N/A",
        "demand": "moderate",
        "mock": True
    }
