"""
Mun-Echarikkai REST API
Secure, high-performance API with authentication and caching.
"""
from fastapi import FastAPI, HTTPException, Depends, Security, status, Request
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from typing import Optional, Dict, Any, List
from sqlalchemy.orm import Session
import time
import hashlib
import secrets
from functools import lru_cache
from datetime import datetime, timedelta
import jwt
import json

# Import modules
from modules.ingestion import normalize_input
from modules.entity_extractor import extract_entities
from modules.question_engine import identify_missing_fields, generate_adaptive_questions
from modules.weather_service import get_weather_summary, get_weather_forecast, get_agricultural_weather
from modules.market_service import get_market_context
from modules.risk_categorizer import categorize_risks
from modules.risk_scorer import adjust_risk_score
from modules.prompt_builder import build_prompt
from modules.llm_service import call_llm
from modules.formatter import parse_llm_response
from config import Config

# Import database
from database import get_db, crud
from database.models import User

# Security configuration
SECRET_KEY = Config.OPENAI_API_KEY or secrets.token_urlsafe(32)
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60

# Security
security = HTTPBearer()

# Initialize FastAPI app
app = FastAPI(
    title="Mun-Echarikkai API",
    description="AI-Powered Rural Risk Intelligence System",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Pydantic models
class RiskAssessmentRequest(BaseModel):
    """Request model for risk assessment."""
    query: str = Field(..., min_length=10, max_length=1000, description="Agricultural query")
    language: str = Field(default="en", pattern="^(en|ta|hi)$", description="Language code")
    latitude: Optional[float] = Field(None, ge=-90, le=90, description="Latitude for weather")
    longitude: Optional[float] = Field(None, ge=-180, le=180, description="Longitude for weather")
    use_ai_crop: bool = Field(default=True, description="Use AI for unknown crops")


class QuickAssessmentRequest(BaseModel):
    """Request model for quick assessment (no LLM)."""
    query: str = Field(..., min_length=10, max_length=1000)
    language: str = Field(default="en", pattern="^(en|ta|hi)$")


class CropKnowledgeRequest(BaseModel):
    """Request model for crop knowledge."""
    crop: str = Field(..., min_length=2, max_length=50)
    use_ai: bool = Field(default=True)


class WeatherRequest(BaseModel):
    """Request model for weather data."""
    latitude: float = Field(..., ge=-90, le=90)
    longitude: float = Field(..., ge=-180, le=180)


# Authentication functions
def verify_api_key(
    credentials: HTTPAuthorizationCredentials = Security(security),
    db: Session = Depends(get_db)
) -> User:
    """
    Verify API key from Authorization header using database.
    
    Args:
        credentials: HTTP authorization credentials
        db: Database session
    
    Returns:
        User object
    
    Raises:
        HTTPException: If API key is invalid
    """
    api_key = credentials.credentials
    
    user = crud.get_user_by_api_key(db, api_key)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API key",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    return user


def check_rate_limit(user: User, db: Session) -> bool:
    """
    Check if user has exceeded rate limit using database.
    
    Args:
        user: User object
        db: Database session
    
    Returns:
        True if within limit, raises HTTPException otherwise
    """
    # Get user's API logs from last hour
    logs = crud.get_user_api_logs(db, user.id, hours=1)
    
    if len(logs) >= user.rate_limit:
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail=f"Rate limit exceeded. Maximum {user.rate_limit} requests per hour.",
        )
    
    return True


# Cache decorator for expensive operations
@lru_cache(maxsize=100)
def cached_market_context(crop: str, use_ai: bool) -> str:
    """Cached market context lookup."""
    import json
    result = get_market_context(crop, use_ai)
    return json.dumps(result)


@lru_cache(maxsize=100)
def cached_weather(lat: float, lon: float) -> str:
    """Cached weather lookup."""
    import json
    result = get_weather_summary(lat, lon)
    return json.dumps(result)


# API Endpoints
@app.get("/")
async def root():
    """Root endpoint with API information."""
    return {
        "name": "Mun-Echarikkai API",
        "version": "1.0.0",
        "status": "operational",
        "endpoints": {
            "risk_assessment": "/api/v1/assess",
            "quick_assessment": "/api/v1/quick-assess",
            "crop_knowledge": "/api/v1/crop/{crop}",
            "weather": "/api/v1/weather",
            "weather_forecast": "/api/v1/weather/forecast",
            "agricultural_weather": "/api/v1/weather/agricultural",
            "health": "/health"
        },
        "docs": "/docs"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "version": "1.0.0"
    }


@app.post("/api/v1/assess")
async def assess_risk(
    request: RiskAssessmentRequest,
    user_info: Dict[str, Any] = Depends(verify_api_key)
):
    """
    Complete risk assessment with LLM analysis.
    
    Requires authentication via API key in Authorization header.
    """
    check_rate_limit(user_info)
    
    start_time = time.time()
    
    try:
        # Step 1: Normalize input
        normalized = normalize_input("query", request.query)
        
        # Step 2: Extract entities
        entities = extract_entities(normalized)
        
        # Step 3: Get weather data
        weather = {}
        if request.latitude and request.longitude:
            weather_json = cached_weather(request.latitude, request.longitude)
            weather = json.loads(weather_json)
        
        # Step 4: Get market data
        market = {}
        crop = entities.get("crop")
        if crop:
            market_json = cached_market_context(crop, request.use_ai_crop)
            market = json.loads(market_json)
        
        # Step 5: Categorize risks
        context_dict = {
            "entities": entities,
            "weather_data": weather,
            "market_data": market,
            "user_responses": {}
        }
        categories = categorize_risks(context_dict)
        
        # Step 6: Build prompt and call LLM
        prompt = build_prompt(entities, weather, market, categories, request.query)
        llm_response = call_llm(prompt)
        
        # Step 7: Parse response
        parsed = parse_llm_response(llm_response)
        
        # Step 8: Adjust risk score
        base_score = parsed.get("risk_score") or 5
        adjusted_score = adjust_risk_score(base_score, entities, weather)
        
        processing_time = time.time() - start_time
        
        return {
            "success": True,
            "data": {
                "entities": entities,
                "weather": weather,
                "market": market,
                "risk_categories": categories,
                "risk_score": adjusted_score,
                "confidence": parsed.get("confidence_level"),
                "high_risks": parsed.get("high_risks", []),
                "medium_risks": parsed.get("medium_risks", []),
                "mitigation": parsed.get("mitigation", []),
                "assumptions": parsed.get("assumptions", [])
            },
            "metadata": {
                "processing_time": round(processing_time, 3),
                "language": request.language,
                "user": user_info["user"],
                "timestamp": datetime.utcnow().isoformat()
            }
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Assessment failed: {str(e)}"
        )


@app.post("/api/v1/quick-assess")
async def quick_assess(
    request: QuickAssessmentRequest,
    user_info: Dict[str, Any] = Depends(verify_api_key)
):
    """
    Quick risk assessment without LLM (faster, lower cost).
    
    Requires authentication via API key in Authorization header.
    """
    check_rate_limit(user_info)
    
    start_time = time.time()
    
    try:
        # Normalize and extract
        normalized = normalize_input("query", request.query)
        entities = extract_entities(normalized)
        
        # Identify missing fields
        missing = identify_missing_fields(entities)
        
        # Quick risk categorization
        context_dict = {"entities": entities, "weather_data": {}, "market_data": {}}
        categories = categorize_risks(context_dict)
        
        # Simple risk score (no LLM)
        base_score = len(categories) + (3 if len(missing) > 3 else len(missing))
        
        processing_time = time.time() - start_time
        
        return {
            "success": True,
            "data": {
                "entities": entities,
                "missing_fields": missing,
                "risk_categories": categories,
                "risk_score": min(base_score, 10),
                "questions": generate_adaptive_questions(missing)
            },
            "metadata": {
                "processing_time": round(processing_time, 3),
                "language": request.language,
                "user": user_info["user"],
                "timestamp": datetime.utcnow().isoformat()
            }
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Quick assessment failed: {str(e)}"
        )


@app.get("/api/v1/crop/{crop}")
async def get_crop_info(
    crop: str,
    use_ai: bool = True,
    user_info: Dict[str, Any] = Depends(verify_api_key)
):
    """
    Get crop knowledge (cached for performance).
    
    Requires authentication via API key in Authorization header.
    """
    check_rate_limit(user_info)
    
    start_time = time.time()
    
    try:
        market_json = cached_market_context(crop, use_ai)
        market = json.loads(market_json)
        
        processing_time = time.time() - start_time
        
        return {
            "success": True,
            "data": market,
            "metadata": {
                "processing_time": round(processing_time, 3),
                "user": user_info["user"],
                "timestamp": datetime.utcnow().isoformat()
            }
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Crop info retrieval failed: {str(e)}"
        )


@app.post("/api/v1/weather")
async def get_weather(
    request: WeatherRequest,
    user_info: Dict[str, Any] = Depends(verify_api_key)
):
    """
    Get weather data (cached for performance).
    
    Requires authentication via API key in Authorization header.
    """
    check_rate_limit(user_info)
    
    start_time = time.time()
    
    try:
        weather_json = cached_weather(request.latitude, request.longitude)
        weather = json.loads(weather_json)
        
        processing_time = time.time() - start_time
        
        return {
            "success": True,
            "data": weather,
            "metadata": {
                "processing_time": round(processing_time, 3),
                "user": user_info["user"],
                "timestamp": datetime.utcnow().isoformat()
            }
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Weather retrieval failed: {str(e)}"
        )


@app.post("/api/v1/weather/forecast")
async def get_weather_forecast_endpoint(
    request: WeatherRequest,
    days: int = 7,
    user_info: Dict[str, Any] = Depends(verify_api_key)
):
    """
    Get weather forecast (7-16 days).
    
    Requires authentication via API key in Authorization header.
    """
    check_rate_limit(user_info)
    
    start_time = time.time()
    
    try:
        forecast = get_weather_forecast(request.latitude, request.longitude, days)
        
        processing_time = time.time() - start_time
        
        return {
            "success": True,
            "data": forecast,
            "metadata": {
                "processing_time": round(processing_time, 3),
                "user": user_info["user"],
                "timestamp": datetime.utcnow().isoformat()
            }
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Forecast retrieval failed: {str(e)}"
        )


@app.post("/api/v1/weather/agricultural")
async def get_agricultural_weather_endpoint(
    request: WeatherRequest,
    user_info: Dict[str, Any] = Depends(verify_api_key)
):
    """
    Get agricultural weather data (soil temp, moisture, ET0).
    
    Requires authentication via API key in Authorization header.
    """
    check_rate_limit(user_info)
    
    start_time = time.time()
    
    try:
        agri_weather = get_agricultural_weather(request.latitude, request.longitude)
        
        processing_time = time.time() - start_time
        
        return {
            "success": True,
            "data": agri_weather,
            "metadata": {
                "processing_time": round(processing_time, 3),
                "user": user_info["user"],
                "timestamp": datetime.utcnow().isoformat()
            }
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Weather retrieval failed: {str(e)}"
        )


# Error handlers
@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    """Custom HTTP exception handler."""
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": False,
            "error": {
                "code": exc.status_code,
                "message": exc.detail
            },
            "metadata": {
                "timestamp": datetime.utcnow().isoformat()
            }
        }
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")
