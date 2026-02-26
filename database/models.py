"""
Database models for Mun-Echarikkai system.
Uses SQLAlchemy ORM for database operations.
"""
from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, Text, JSON, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid

Base = declarative_base()


class User(Base):
    """User model for authentication and tracking."""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False, index=True)
    email = Column(String(100), unique=True, nullable=False, index=True)
    api_key = Column(String(100), unique=True, nullable=False, index=True)
    rate_limit = Column(Integer, default=100)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    assessments = relationship("Assessment", back_populates="user")
    api_logs = relationship("APILog", back_populates="user")
    
    def __repr__(self):
        return f"<User(username='{self.username}', email='{self.email}')>"


class Assessment(Base):
    """Risk assessment records."""
    __tablename__ = "assessments"
    
    id = Column(Integer, primary_key=True, index=True)
    assessment_id = Column(String(36), unique=True, default=lambda: str(uuid.uuid4()), index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # Input data
    query = Column(Text, nullable=False)
    language = Column(String(5), default="en")
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)
    
    # Extracted entities
    entities = Column(JSON, nullable=True)
    
    # Assessment results
    risk_score = Column(Integer, nullable=True)
    confidence_level = Column(String(20), nullable=True)
    risk_categories = Column(JSON, nullable=True)
    high_risks = Column(JSON, nullable=True)
    medium_risks = Column(JSON, nullable=True)
    mitigation_actions = Column(JSON, nullable=True)
    
    # Weather and market data
    weather_data = Column(JSON, nullable=True)
    market_data = Column(JSON, nullable=True)
    
    # Metadata
    processing_time = Column(Float, nullable=True)
    assessment_type = Column(String(20), default="complete")  # complete, quick
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    
    # Relationships
    user = relationship("User", back_populates="assessments")
    
    def __repr__(self):
        return f"<Assessment(id='{self.assessment_id}', risk_score={self.risk_score})>"


class APILog(Base):
    """API request logging for analytics and monitoring."""
    __tablename__ = "api_logs"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # Request details
    endpoint = Column(String(100), nullable=False, index=True)
    method = Column(String(10), nullable=False)
    request_data = Column(JSON, nullable=True)
    
    # Response details
    status_code = Column(Integer, nullable=False)
    response_time = Column(Float, nullable=False)
    success = Column(Boolean, default=True)
    error_message = Column(Text, nullable=True)
    
    # Metadata
    ip_address = Column(String(50), nullable=True)
    user_agent = Column(String(200), nullable=True)
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)
    
    # Relationships
    user = relationship("User", back_populates="api_logs")
    
    def __repr__(self):
        return f"<APILog(endpoint='{self.endpoint}', status={self.status_code})>"


class CropKnowledge(Base):
    """Crop knowledge cache for faster lookups."""
    __tablename__ = "crop_knowledge"
    
    id = Column(Integer, primary_key=True, index=True)
    crop_name = Column(String(50), unique=True, nullable=False, index=True)
    
    # Crop information
    season = Column(String(100), nullable=True)
    water_requirement = Column(String(20), nullable=True)
    temperature_range = Column(String(50), nullable=True)
    price_range = Column(String(50), nullable=True)
    demand = Column(String(20), nullable=True)
    
    # Lists stored as JSON
    common_pests = Column(JSON, nullable=True)
    common_diseases = Column(JSON, nullable=True)
    
    # Additional AI-generated data
    best_practices = Column(JSON, nullable=True)
    risk_factors = Column(JSON, nullable=True)
    
    # Metadata
    source = Column(String(20), default="static")  # static, ai_generated
    last_updated = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    access_count = Column(Integer, default=0)
    
    def __repr__(self):
        return f"<CropKnowledge(crop='{self.crop_name}', source='{self.source}')>"


class WeatherCache(Base):
    """Weather data cache to reduce API calls."""
    __tablename__ = "weather_cache"
    
    id = Column(Integer, primary_key=True, index=True)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    
    # Weather data
    temperature = Column(Float, nullable=True)
    humidity = Column(Float, nullable=True)
    wind_speed = Column(Float, nullable=True)
    precipitation = Column(Float, nullable=True)
    conditions = Column(String(100), nullable=True)
    weather_code = Column(Integer, nullable=True)
    
    # Metadata
    fetched_at = Column(DateTime, default=datetime.utcnow, index=True)
    expires_at = Column(DateTime, nullable=False)
    
    def __repr__(self):
        return f"<WeatherCache(lat={self.latitude}, lon={self.longitude})>"


class Analytics(Base):
    """Analytics and statistics."""
    __tablename__ = "analytics"
    
    id = Column(Integer, primary_key=True, index=True)
    date = Column(DateTime, nullable=False, index=True)
    
    # Usage statistics
    total_requests = Column(Integer, default=0)
    successful_requests = Column(Integer, default=0)
    failed_requests = Column(Integer, default=0)
    
    # Assessment statistics
    total_assessments = Column(Integer, default=0)
    quick_assessments = Column(Integer, default=0)
    complete_assessments = Column(Integer, default=0)
    
    # Performance metrics
    avg_response_time = Column(Float, default=0.0)
    max_response_time = Column(Float, default=0.0)
    min_response_time = Column(Float, default=0.0)
    
    # Popular crops
    top_crops = Column(JSON, nullable=True)
    
    # Risk distribution
    high_risk_count = Column(Integer, default=0)
    medium_risk_count = Column(Integer, default=0)
    low_risk_count = Column(Integer, default=0)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f"<Analytics(date='{self.date}', requests={self.total_requests})>"
