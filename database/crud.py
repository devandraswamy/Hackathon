"""
CRUD operations for database models.
"""
from sqlalchemy.orm import Session
from sqlalchemy import func, and_
from typing import List, Optional, Dict, Any
from datetime import datetime, timedelta
import secrets

from database.models import User, Assessment, APILog, CropKnowledge, WeatherCache, Analytics


# User operations
def create_user(db: Session, username: str, email: str, rate_limit: int = 100) -> User:
    """Create a new user with API key."""
    api_key = secrets.token_urlsafe(32)
    
    user = User(
        username=username,
        email=email,
        api_key=api_key,
        rate_limit=rate_limit
    )
    
    db.add(user)
    db.commit()
    db.refresh(user)
    
    return user


def get_user_by_api_key(db: Session, api_key: str) -> Optional[User]:
    """Get user by API key."""
    return db.query(User).filter(User.api_key == api_key, User.is_active == True).first()


def get_user_by_username(db: Session, username: str) -> Optional[User]:
    """Get user by username."""
    return db.query(User).filter(User.username == username).first()


def get_all_users(db: Session, skip: int = 0, limit: int = 100) -> List[User]:
    """Get all users."""
    return db.query(User).offset(skip).limit(limit).all()


def update_user_rate_limit(db: Session, user_id: int, rate_limit: int) -> User:
    """Update user rate limit."""
    user = db.query(User).filter(User.id == user_id).first()
    if user:
        user.rate_limit = rate_limit
        db.commit()
        db.refresh(user)
    return user


def deactivate_user(db: Session, user_id: int) -> User:
    """Deactivate user."""
    user = db.query(User).filter(User.id == user_id).first()
    if user:
        user.is_active = False
        db.commit()
        db.refresh(user)
    return user


# Assessment operations
def create_assessment(
    db: Session,
    user_id: int,
    query: str,
    language: str,
    entities: Dict[str, Any],
    risk_score: int,
    confidence_level: str,
    risk_categories: List[str],
    high_risks: List[str],
    medium_risks: List[str],
    mitigation_actions: List[str],
    weather_data: Dict[str, Any],
    market_data: Dict[str, Any],
    processing_time: float,
    assessment_type: str = "complete",
    latitude: Optional[float] = None,
    longitude: Optional[float] = None
) -> Assessment:
    """Create a new assessment record."""
    assessment = Assessment(
        user_id=user_id,
        query=query,
        language=language,
        latitude=latitude,
        longitude=longitude,
        entities=entities,
        risk_score=risk_score,
        confidence_level=confidence_level,
        risk_categories=risk_categories,
        high_risks=high_risks,
        medium_risks=medium_risks,
        mitigation_actions=mitigation_actions,
        weather_data=weather_data,
        market_data=market_data,
        processing_time=processing_time,
        assessment_type=assessment_type
    )
    
    db.add(assessment)
    db.commit()
    db.refresh(assessment)
    
    return assessment


def get_assessment(db: Session, assessment_id: str) -> Optional[Assessment]:
    """Get assessment by ID."""
    return db.query(Assessment).filter(Assessment.assessment_id == assessment_id).first()


def get_user_assessments(
    db: Session,
    user_id: int,
    skip: int = 0,
    limit: int = 100
) -> List[Assessment]:
    """Get all assessments for a user."""
    return db.query(Assessment).filter(
        Assessment.user_id == user_id
    ).order_by(Assessment.created_at.desc()).offset(skip).limit(limit).all()


def get_recent_assessments(db: Session, days: int = 7, limit: int = 100) -> List[Assessment]:
    """Get recent assessments."""
    since = datetime.utcnow() - timedelta(days=days)
    return db.query(Assessment).filter(
        Assessment.created_at >= since
    ).order_by(Assessment.created_at.desc()).limit(limit).all()


# API Log operations
def create_api_log(
    db: Session,
    user_id: int,
    endpoint: str,
    method: str,
    status_code: int,
    response_time: float,
    success: bool,
    request_data: Optional[Dict[str, Any]] = None,
    error_message: Optional[str] = None,
    ip_address: Optional[str] = None,
    user_agent: Optional[str] = None
) -> APILog:
    """Create API log entry."""
    log = APILog(
        user_id=user_id,
        endpoint=endpoint,
        method=method,
        request_data=request_data,
        status_code=status_code,
        response_time=response_time,
        success=success,
        error_message=error_message,
        ip_address=ip_address,
        user_agent=user_agent
    )
    
    db.add(log)
    db.commit()
    db.refresh(log)
    
    return log


def get_user_api_logs(
    db: Session,
    user_id: int,
    hours: int = 1
) -> List[APILog]:
    """Get user's API logs for rate limiting."""
    since = datetime.utcnow() - timedelta(hours=hours)
    return db.query(APILog).filter(
        and_(APILog.user_id == user_id, APILog.timestamp >= since)
    ).all()


def get_api_logs(db: Session, skip: int = 0, limit: int = 100) -> List[APILog]:
    """Get all API logs."""
    return db.query(APILog).order_by(APILog.timestamp.desc()).offset(skip).limit(limit).all()


# Crop Knowledge operations
def create_or_update_crop(
    db: Session,
    crop_name: str,
    season: str,
    water_requirement: str,
    temperature_range: str,
    price_range: str,
    demand: str,
    common_pests: List[str],
    common_diseases: List[str],
    source: str = "static",
    best_practices: Optional[List[str]] = None,
    risk_factors: Optional[List[str]] = None
) -> CropKnowledge:
    """Create or update crop knowledge."""
    crop = db.query(CropKnowledge).filter(CropKnowledge.crop_name == crop_name.lower()).first()
    
    if crop:
        # Update existing
        crop.season = season
        crop.water_requirement = water_requirement
        crop.temperature_range = temperature_range
        crop.price_range = price_range
        crop.demand = demand
        crop.common_pests = common_pests
        crop.common_diseases = common_diseases
        crop.source = source
        crop.best_practices = best_practices
        crop.risk_factors = risk_factors
        crop.last_updated = datetime.utcnow()
    else:
        # Create new
        crop = CropKnowledge(
            crop_name=crop_name.lower(),
            season=season,
            water_requirement=water_requirement,
            temperature_range=temperature_range,
            price_range=price_range,
            demand=demand,
            common_pests=common_pests,
            common_diseases=common_diseases,
            source=source,
            best_practices=best_practices,
            risk_factors=risk_factors
        )
        db.add(crop)
    
    db.commit()
    db.refresh(crop)
    
    return crop


def get_crop(db: Session, crop_name: str) -> Optional[CropKnowledge]:
    """Get crop knowledge."""
    crop = db.query(CropKnowledge).filter(CropKnowledge.crop_name == crop_name.lower()).first()
    if crop:
        crop.access_count += 1
        db.commit()
    return crop


def get_all_crops(db: Session) -> List[CropKnowledge]:
    """Get all crops."""
    return db.query(CropKnowledge).all()


# Weather Cache operations
def cache_weather(
    db: Session,
    latitude: float,
    longitude: float,
    temperature: float,
    humidity: float,
    wind_speed: float,
    precipitation: float,
    conditions: str,
    weather_code: int,
    cache_duration_hours: int = 1
) -> WeatherCache:
    """Cache weather data."""
    expires_at = datetime.utcnow() + timedelta(hours=cache_duration_hours)
    
    weather = WeatherCache(
        latitude=latitude,
        longitude=longitude,
        temperature=temperature,
        humidity=humidity,
        wind_speed=wind_speed,
        precipitation=precipitation,
        conditions=conditions,
        weather_code=weather_code,
        expires_at=expires_at
    )
    
    db.add(weather)
    db.commit()
    db.refresh(weather)
    
    return weather


def get_cached_weather(db: Session, latitude: float, longitude: float) -> Optional[WeatherCache]:
    """Get cached weather if not expired."""
    now = datetime.utcnow()
    
    # Find weather within 0.1 degree radius
    weather = db.query(WeatherCache).filter(
        and_(
            WeatherCache.latitude.between(latitude - 0.1, latitude + 0.1),
            WeatherCache.longitude.between(longitude - 0.1, longitude + 0.1),
            WeatherCache.expires_at > now
        )
    ).order_by(WeatherCache.fetched_at.desc()).first()
    
    return weather


def clean_expired_weather(db: Session):
    """Remove expired weather cache entries."""
    now = datetime.utcnow()
    db.query(WeatherCache).filter(WeatherCache.expires_at < now).delete()
    db.commit()


# Analytics operations
def update_analytics(db: Session, date: datetime, **kwargs):
    """Update analytics for a specific date."""
    analytics = db.query(Analytics).filter(
        func.date(Analytics.date) == date.date()
    ).first()
    
    if not analytics:
        analytics = Analytics(date=date)
        db.add(analytics)
    
    for key, value in kwargs.items():
        if hasattr(analytics, key):
            setattr(analytics, key, value)
    
    db.commit()
    db.refresh(analytics)
    
    return analytics


def get_analytics(db: Session, days: int = 7) -> List[Analytics]:
    """Get analytics for last N days."""
    since = datetime.utcnow() - timedelta(days=days)
    return db.query(Analytics).filter(Analytics.date >= since).order_by(Analytics.date.desc()).all()
