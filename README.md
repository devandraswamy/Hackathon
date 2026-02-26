# Mun-Echarikkai 🌾

Rural Risk Intelligence System - AI-powered agricultural risk assessment platform.

## Architecture

Production-grade modular system with strict separation of concerns:

- **Frontend**: Streamlit (UI only)
- **Business Logic**: Modular services in `/modules`
- **Data Flow**: DecisionContext object as central data structure
- **External APIs**: Abstracted via service layers
- **LLM Access**: Abstracted via llm_service

## Project Structure

```
mun-echarikkai/
├── app.py                      # Streamlit frontend
├── config.py                   # Configuration management
├── requirements.txt            # Dependencies
├── modules/
│   ├── ingestion.py           # Query ingestion & DecisionContext
│   ├── entity_extractor.py    # Entity extraction from queries
│   ├── question_engine.py     # Clarifying question generation
│   ├── risk_categorizer.py    # Risk categorization logic
│   ├── weather_service.py     # Weather API abstraction
│   ├── market_service.py      # Market data abstraction
│   ├── prompt_builder.py      # LLM prompt construction
│   ├── llm_service.py         # LLM interaction abstraction
│   ├── risk_scorer.py         # Risk scoring algorithms
│   ├── formatter.py           # Output formatting
│   └── language_service.py    # Multilingual support
├── data/
│   └── crop_knowledge.json    # Crop knowledge base
└── README.md
```

## Setup

### Prerequisites
- Python 3.10+
- PostgreSQL 12+ (recommended) or SQLite (development)
- pip package manager

### Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Setup PostgreSQL (recommended)
# See POSTGRESQL_SETUP.md for detailed instructions
createdb mun_echarikkai
python test_postgresql.py

# 3. Initialize database
python init_database.py

# 4. Run application
streamlit run app.py
# Or run API: python api.py
```

For detailed setup instructions, see [SETUP_GUIDE.md](SETUP_GUIDE.md).

For PostgreSQL setup, see [DATABASE_GUIDE.md](DATABASE_GUIDE.md).

### Web Application

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Configure environment variables:
```bash
cp .env.example .env
# Edit .env and add your API keys
export OPENAI_API_KEY="your-key-here"
export WEATHER_API_KEY="your-weather-api-key"  # Optional
```

3. Run the Streamlit application:
```bash
streamlit run app.py
# Or: python -m streamlit run app.py
```

### REST API

1. Install dependencies (if not already done):
```bash
pip install -r requirements.txt
```

2. Run the FastAPI server:
```bash
python api.py
# Or: uvicorn api:app --host 0.0.0.0 --port 8000 --reload
```

3. Access API documentation:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
- API Docs: See [API_DOCUMENTATION.md](API_DOCUMENTATION.md)

4. Test the API:
```bash
python test_api.py
```

## API Features

### Security
✅ **API Key Authentication** - Bearer token required for all endpoints
✅ **Rate Limiting** - 100 requests/hour per API key
✅ **Input Validation** - Pydantic models with strict validation
✅ **CORS Protection** - Configurable allowed origins
✅ **Secure Error Handling** - No sensitive data in error messages

### Performance
⚡ **Response Times:**
- Quick Assessment: 100-200ms
- Crop Knowledge (cached): 5-10ms
- Weather Data (cached): 5-10ms
- Complete Assessment: 2-5 seconds (includes LLM)

⚡ **Optimization:**
- LRU caching for crop and weather data
- Async request handling
- Connection pooling
- Minimal dependencies

### Endpoints
- `POST /api/v1/assess` - Complete risk assessment with LLM
- `POST /api/v1/quick-assess` - Fast rule-based assessment
- `GET /api/v1/crop/{crop}` - Crop knowledge lookup
- `POST /api/v1/weather` - Current weather data retrieval
- `POST /api/v1/weather/forecast` - Weather forecast (7-16 days)
- `POST /api/v1/weather/agricultural` - Agricultural weather (soil temp, moisture, ET0)
- `GET /health` - Health check

See [API_DOCUMENTATION.md](API_DOCUMENTATION.md) for complete API reference.

## Engineering Standards

- Python 3.10+
- Type hints everywhere
- Docstrings for all public functions
- Stateless service functions
- Clean separation of concerns
- No unnecessary frameworks

## Features

- Multilingual support (English, Tamil, Hindi)
- Entity extraction from natural language queries
- Intelligent clarifying questions
- **Open-Source Weather Integration**: Free Open-Meteo API with no API key required
  - Current weather conditions
  - 7-16 day weather forecasts
  - Agricultural weather data (evapotranspiration, sunshine duration)
- Market data analysis
- Multi-factor risk scoring
- Actionable recommendations
- **AI-Powered Crop Knowledge**: Automatically provides information for any crop, even if not in the static database

## Weather API Integration

The system uses **Open-Meteo**, a completely free and open-source weather API:

### Why Open-Meteo?
✅ **Completely Free** - No API key required
✅ **No Rate Limits** - Unlimited requests
✅ **Open Source** - Transparent and community-driven
✅ **High Accuracy** - Uses multiple weather models
✅ **Global Coverage** - Works worldwide
✅ **Agricultural Data** - Soil temperature, moisture, ET0

### Available Weather Data:
1. **Current Weather**: Temperature, humidity, wind speed, precipitation, conditions
2. **Weather Forecast**: 7-16 day forecasts with daily min/max temperatures
3. **Agricultural Weather**: Evapotranspiration (ET0), sunshine duration

### Usage:
```python
from modules.weather_service import (
    get_weather_summary,
    get_weather_forecast,
    get_agricultural_weather
)

# Current weather
weather = get_weather_summary(latitude=11.6643, longitude=78.1460)

# 7-day forecast
forecast = get_weather_forecast(latitude=11.6643, longitude=78.1460, days=7)

# Agricultural data
agri_weather = get_agricultural_weather(latitude=11.6643, longitude=78.1460)
```

See [WEATHER_API_GUIDE.md](WEATHER_API_GUIDE.md) for complete documentation.

## AI-Powered Crop Knowledge

The system uses AI to provide comprehensive crop information when crops aren't available in the static database:

### Features:
- **Dynamic Crop Information**: Get details about any crop, not just those in the database
- **Context-Aware Recommendations**: AI provides specific advice based on location, weather, and market conditions
- **Crop Suitability Assessment**: Validates if a crop is suitable for given conditions
- **Knowledge Enrichment**: Enhances static data with AI-generated insights

### How it Works:
1. System first checks static database (`data/crop_knowledge.json`)
2. If crop not found, AI generates comprehensive information:
   - Growing season and duration
   - Water and temperature requirements
   - Common pests and diseases
   - Market prices and demand
   - Best practices and recommendations
3. AI responses are structured and validated
4. Falls back gracefully if AI is unavailable

### Configuration:
```bash
# Enable/disable AI crop knowledge
USE_AI_CROP_KNOWLEDGE=true
```

### Example Use Cases:
- **Unknown Crops**: User asks about "quinoa" or "chia seeds" not in database
- **Regional Varieties**: Specific local crop varieties
- **New Crops**: Recently introduced crops
- **Enrichment**: Add best practices to existing crop data

## Module Responsibilities

- **ingestion**: Validates and structures user input
- **entity_extractor**: Extracts structured data from queries
- **question_engine**: Generates context-aware questions
- **weather_service**: Fetches weather data
- **market_service**: Retrieves market information
- **risk_categorizer**: Identifies risk types
- **risk_scorer**: Calculates risk scores
- **formatter**: Formats output for display
- **language_service**: Handles multilingual support
- **llm_service**: Manages LLM interactions
- **prompt_builder**: Constructs LLM prompts

## DecisionContext Object

Central data structure that flows through the pipeline:

```python
@dataclass
class DecisionContext:
    raw_query: str
    language: str
    entities: Dict[str, Any]
    questions: List[str]
    user_responses: Dict[str, str]
    weather_data: Dict[str, Any]
    market_data: Dict[str, Any]
    risk_categories: List[str]
    risk_scores: Dict[str, float]
    final_recommendation: str
```

## Documentation

- **[README.md](README.md)** - Project overview and quick start
- **[SETUP_GUIDE.md](SETUP_GUIDE.md)** - Complete setup instructions
- **[DATABASE_GUIDE.md](DATABASE_GUIDE.md)** - Database setup and management (PostgreSQL & SQLite)
- **[DATABASE_DOCUMENTATION.md](DATABASE_DOCUMENTATION.md)** - Database schema reference
- **[API_DOCUMENTATION.md](API_DOCUMENTATION.md)** - REST API reference
- **[WEATHER_API_GUIDE.md](WEATHER_API_GUIDE.md)** - Weather API integration guide
- **[CHANGELOG.md](CHANGELOG.md)** - Version history and changes


## License

MIT
