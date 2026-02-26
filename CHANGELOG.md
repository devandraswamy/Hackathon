# Changelog

## [1.2.0] - 2026-02-25

### Added - PostgreSQL Database Support

#### New Features
- **PostgreSQL Support**: Full PostgreSQL database integration for production use
- **Database Configuration**: Flexible configuration supporting both PostgreSQL and SQLite
- **Connection Pooling**: Optimized connection pooling for PostgreSQL
- **Test Suite**: Comprehensive PostgreSQL testing script (`test_postgresql.py`)

#### Configuration
- Added `DATABASE_URL` to environment configuration
- Default PostgreSQL connection: `postgresql://postgres:postgres@localhost:5432/mun_echarikkai`
- Automatic database type detection (PostgreSQL vs SQLite)
- Connection pool settings:
  - `pool_size`: 10 connections
  - `max_overflow`: 20 connections
  - `pool_recycle`: 3600 seconds
  - `pool_pre_ping`: Enabled for connection verification

#### Documentation
- Created `DATABASE_GUIDE.md` - Complete database guide (all-in-one)
  - PostgreSQL installation (Windows, Linux, macOS)
  - SQLite setup
  - Database creation and user setup
  - Configuration and environment variables
  - Migration from SQLite
  - Backup and restore procedures
  - Troubleshooting guide
  - Performance tuning
  - Security best practices
  - Monitoring and maintenance
  - Quick reference commands

#### Dependencies
- Added `psycopg2-binary>=2.9.9` for PostgreSQL driver

#### Database Module Updates
- Enhanced `database/database.py`:
  - Reads DATABASE_URL from Config class
  - Automatic engine configuration based on database type
  - PostgreSQL-specific connection pooling
  - SQLite-specific threading configuration
  - Database type logging
- Updated `config.py`:
  - Added DATABASE_URL configuration
  - Default PostgreSQL connection string

#### Testing
- `test_postgresql.py` - Comprehensive test suite:
  - Connection testing
  - Database information retrieval
  - Table creation verification
  - CRUD operations testing
  - Performance benchmarking
  - Detailed error messages and troubleshooting tips

#### Benefits
- ✅ Production-ready database
- ✅ Better performance and scalability
- ✅ ACID compliance
- ✅ Advanced features (JSON, full-text search, etc.)
- ✅ Better concurrent access handling
- ✅ Robust backup and recovery
- ✅ Industry-standard database

#### Migration Path
- Existing SQLite users can continue using SQLite
- Easy migration to PostgreSQL via environment variable
- No code changes required
- Data migration tools documented

---

## [1.1.0] - 2026-02-25

### Added - Open-Source Weather API Integration

#### New Features
- **Weather Forecast Endpoint**: 7-16 day weather forecasts via `/api/v1/weather/forecast`
- **Agricultural Weather Endpoint**: Specialized agricultural data via `/api/v1/weather/agricultural`
- **Enhanced Weather Service**: Three weather functions now available:
  - `get_weather_summary()` - Current weather conditions
  - `get_weather_forecast()` - Multi-day forecasts
  - `get_agricultural_weather()` - Agricultural-specific data

#### Weather Data Available
- Current weather: Temperature, humidity, wind speed, precipitation, conditions, day/night indicator
- Forecast: Daily min/max temperatures, precipitation probability, weather conditions
- Agricultural: Evapotranspiration (ET0), sunshine duration

#### Technical Details
- Uses Open-Meteo API (completely free, no API key required)
- No rate limits - unlimited requests
- Global coverage
- High accuracy from multiple weather models
- Response time: 100-300ms average

#### Documentation
- Created `WEATHER_API_GUIDE.md` - Comprehensive weather API documentation
- Created `test_weather_api.py` - Weather API test suite
- Updated `README.md` with weather integration details
- Updated `API_DOCUMENTATION.md` with new endpoints

#### API Changes
- Added `POST /api/v1/weather/forecast` endpoint
- Added `POST /api/v1/weather/agricultural` endpoint
- Updated root endpoint to list new weather endpoints
- Added json import to api.py
- Fixed FastAPI app initialization

#### Testing
- All weather tests passing (3/3)
- Current weather: ✅ Working
- Weather forecast: ✅ Working
- Agricultural weather: ✅ Working

#### Benefits
- ✅ No API key required
- ✅ No rate limits
- ✅ Open source
- ✅ Global coverage
- ✅ Agricultural data support
- ✅ Free forever

---

## [1.0.0] - 2026-02-24

### Initial Release

#### Core Features
- Modular Python architecture with strict separation of concerns
- Streamlit web application
- FastAPI REST API with authentication
- SQLite/PostgreSQL database integration
- Multilingual support (English, Tamil, Hindi)
- AI-powered crop knowledge system
- Entity extraction from natural language
- Risk categorization and scoring
- LLM integration (Ollama + OpenAI)

#### Modules
- ingestion.py - Query normalization
- entity_extractor.py - Entity extraction
- question_engine.py - Adaptive questions
- risk_categorizer.py - Risk categorization
- weather_service.py - Weather data (Open-Meteo)
- market_service.py - Market data + AI crop knowledge
- prompt_builder.py - LLM prompt construction
- llm_service.py - LLM abstraction
- risk_scorer.py - Risk scoring
- formatter.py - Output formatting
- language_service.py - Multilingual support
- ai_crop_knowledge.py - AI crop information

#### API Endpoints
- POST /api/v1/assess - Complete risk assessment
- POST /api/v1/quick-assess - Fast assessment
- GET /api/v1/crop/{crop} - Crop knowledge
- POST /api/v1/weather - Current weather
- GET /health - Health check

#### Database
- 6 tables: users, assessments, api_logs, crop_knowledge, weather_cache, analytics
- SQLAlchemy ORM
- Migration support with Alembic
- Initialization script

#### Security
- API key authentication
- Rate limiting (100 req/hour)
- Input validation
- CORS protection

#### Documentation
- README.md - Project overview
- API_DOCUMENTATION.md - API reference
- DATABASE_DOCUMENTATION.md - Database schema
- SETUP_GUIDE.md - Setup instructions
