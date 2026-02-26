# Mun-Echarikkai Setup Guide

Complete setup guide for the AI-Powered Rural Risk Intelligence System.

## Quick Start

```bash
# 1. Clone repository
git clone <repository-url>
cd mun-echarikkai

# 2. Install dependencies
pip install -r requirements.txt

# 3. Initialize database
python init_database.py

# 4. Start API server
python api.py

# 5. Start web application (in another terminal)
streamlit run app.py
```

## Detailed Setup

### 1. Prerequisites

- Python 3.10 or higher
- pip (Python package manager)
- Git
- PostgreSQL 12+ (recommended for production)
- SQLite (included with Python, for development)

### 2. Installation

```bash
# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Environment Configuration

Create `.env` file:

```bash
cp .env.example .env
```

Edit `.env` and configure:

```bash
# Database Configuration
# PostgreSQL (Production - Recommended)
DATABASE_URL=postgresql://mun_user:password@localhost:5432/mun_echarikkai

# SQLite (Development - Default)
# DATABASE_URL=sqlite:///./mun_echarikkai.db

# LLM Configuration (choose one)

# Option 1: OpenAI
OPENAI_API_KEY=your-openai-api-key

# Option 2: Ollama (local)
OLLAMA_ENDPOINT=http://localhost:11434/api/generate
OLLAMA_MODEL=llama2

# Weather API (uses free Open-Meteo by default)
WEATHER_API_KEY=your-openweathermap-key

# AI Features
USE_AI_CROP_KNOWLEDGE=true
```

### 4. Database Setup

#### Option A: PostgreSQL (Recommended for Production)

**See [DATABASE_GUIDE.md](DATABASE_GUIDE.md) for complete PostgreSQL setup guide.**

Quick setup:

```bash
# 1. Install PostgreSQL (if not installed)
# Windows: Download from https://www.postgresql.org/download/windows/
# Linux: sudo apt install postgresql postgresql-contrib
# macOS: brew install postgresql@15

# 2. Create database and user
psql -U postgres
CREATE DATABASE mun_echarikkai;
CREATE USER mun_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE mun_echarikkai TO mun_user;
\c mun_echarikkai
GRANT ALL ON SCHEMA public TO mun_user;
\q

# 3. Update .env with PostgreSQL URL
DATABASE_URL=postgresql://mun_user:your_password@localhost:5432/mun_echarikkai

# 4. Install PostgreSQL driver
pip install psycopg2-binary

# 5. Test connection
python test_postgresql.py

# 6. Initialize database
python init_database.py
```

#### Option B: SQLite (Development)

```bash
# SQLite is included with Python, no installation needed
# Just initialize the database
python init_database.py
```

**Database initialization creates:**
- All required tables (users, assessments, api_logs, crop_knowledge, weather_cache, analytics)
- Demo users with API keys
- Initial crop knowledge data

**Demo API Keys:**
- Check console output after running `init_database.py`
- Keys are displayed for: demo_user, test_user, admin_user

### 5. Running the Application

#### Option A: Web Application (Streamlit)

```bash
streamlit run app.py
```

Access at: http://localhost:8501

#### Option B: REST API (FastAPI)

```bash
python api.py
```

Access at:
- API: http://localhost:8000
- Docs: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

#### Option C: Both (Recommended)

Terminal 1:
```bash
python api.py
```

Terminal 2:
```bash
streamlit run app.py
```

### 6. Testing

```bash
# Test API endpoints
python test_api.py

# Run with specific API key
API_KEY=your-api-key python test_api.py
```

## Features

### Web Application
- ✅ Multilingual UI (English, Tamil, Hindi)
- ✅ Interactive risk assessment
- ✅ Real-time weather integration
- ✅ Market intelligence
- ✅ AI-powered recommendations

### REST API
- ✅ Secure authentication (API keys)
- ✅ Rate limiting (100 req/hour)
- ✅ Response caching
- ✅ Database integration
- ✅ Analytics and logging
- ✅ Interactive documentation

### Database
- ✅ User management
- ✅ Assessment history
- ✅ API request logging
- ✅ Crop knowledge cache
- ✅ Weather data cache
- ✅ Analytics tracking

## Architecture

```
mun-echarikkai/
├── app.py                      # Streamlit web application
├── api.py                      # FastAPI REST API
├── init_database.py            # Database initialization
├── test_api.py                 # API test suite
├── config.py                   # Configuration
├── requirements.txt            # Dependencies
├── modules/                    # Business logic modules
│   ├── ingestion.py           # Input processing
│   ├── entity_extractor.py    # Entity extraction
│   ├── question_engine.py     # Question generation
│   ├── risk_categorizer.py    # Risk categorization
│   ├── risk_scorer.py         # Risk scoring
│   ├── weather_service.py     # Weather API
│   ├── market_service.py      # Market data
│   ├── ai_crop_knowledge.py   # AI crop intelligence
│   ├── llm_service.py         # LLM integration
│   ├── prompt_builder.py      # Prompt engineering
│   ├── formatter.py           # Output formatting
│   ├── language_service.py    # Multilingual support
│   └── translations.py        # UI translations
├── database/                   # Database layer
│   ├── models.py              # SQLAlchemy models
│   ├── database.py            # Connection management
│   ├── crud.py                # CRUD operations
│   └── __init__.py
├── data/
│   └── crop_knowledge.json    # Static crop data
└── docs/
    ├── API_DOCUMENTATION.md   # API reference
    ├── DATABASE_DOCUMENTATION.md
    └── SETUP_GUIDE.md         # This file
```

## Usage Examples

### Web Application

1. Open http://localhost:8501
2. Select language (English/Tamil/Hindi)
3. Enter agricultural query
4. Answer clarifying questions (optional)
5. View risk assessment and recommendations

### REST API

**Python:**
```python
import requests

API_KEY = "your-api-key"
headers = {"Authorization": f"Bearer {API_KEY}"}

response = requests.post(
    "http://localhost:8000/api/v1/assess",
    headers=headers,
    json={
        "query": "rice cultivation in Salem",
        "language": "en",
        "latitude": 11.6643,
        "longitude": 78.1460
    }
)

print(response.json())
```

**cURL:**
```bash
curl -X POST "http://localhost:8000/api/v1/assess" \
  -H "Authorization: Bearer your-api-key" \
  -H "Content-Type: application/json" \
  -d '{"query": "rice cultivation", "language": "en"}'
```

## Configuration Options

### LLM Provider

**OpenAI (Cloud):**
```bash
export OPENAI_API_KEY="sk-..."
```

**Ollama (Local):**
```bash
# Install Ollama
curl https://ollama.ai/install.sh | sh

# Pull model
ollama pull llama2

# Configure
export OLLAMA_ENDPOINT="http://localhost:11434/api/generate"
export OLLAMA_MODEL="llama2"
```

### Database

**SQLite (Development):**
```bash
DATABASE_URL="sqlite:///./mun_echarikkai.db"
```

**PostgreSQL (Production):**
```bash
DATABASE_URL="postgresql://user:password@localhost/mun_echarikkai"
```

### Weather API

**Open-Meteo (Free, No Key):**
- Automatically used
- No configuration needed

**OpenWeatherMap (Optional):**
```bash
export WEATHER_API_KEY="your-key"
```

## Troubleshooting

### Issue: Module not found

```bash
pip install -r requirements.txt
```

### Issue: Database locked (SQLite)

```bash
# Close all connections and restart
rm mun_echarikkai.db
python init_database.py
```

### Issue: API key invalid

```bash
# Reinitialize database to get new keys
python init_database.py
```

### Issue: LLM not responding

**For OpenAI:**
- Check API key is valid
- Check internet connection
- Verify account has credits

**For Ollama:**
```bash
# Check if Ollama is running
ollama list

# Start Ollama
ollama serve

# Pull model if needed
ollama pull llama2
```

### Issue: Port already in use

**API (port 8000):**
```bash
# Find process
lsof -i :8000  # Linux/Mac
netstat -ano | findstr :8000  # Windows

# Kill process or use different port
uvicorn api:app --port 8001
```

**Streamlit (port 8501):**
```bash
streamlit run app.py --server.port 8502
```

## Production Deployment

### 1. Environment Setup

```bash
# Use production database
export DATABASE_URL="postgresql://user:pass@host/db"

# Secure API keys
export OPENAI_API_KEY="production-key"

# Disable debug mode
export DEBUG=false
```

### 2. Run with Gunicorn

```bash
pip install gunicorn

gunicorn api:app \
  --workers 4 \
  --worker-class uvicorn.workers.UvicornWorker \
  --bind 0.0.0.0:8000
```

### 3. Use Nginx Reverse Proxy

```nginx
server {
    listen 80;
    server_name api.mun-echarikkai.com;

    location / {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### 4. Enable HTTPS

```bash
# Install certbot
sudo apt install certbot python3-certbot-nginx

# Get certificate
sudo certbot --nginx -d api.mun-echarikkai.com
```

### 5. Docker Deployment

```dockerfile
FROM python:3.10-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["uvicorn", "api:app", "--host", "0.0.0.0", "--port", "8000"]
```

```bash
docker build -t mun-echarikkai .
docker run -p 8000:8000 mun-echarikkai
```

## Support

- **Documentation**: See `/docs` folder
- **API Docs**: http://localhost:8000/docs
- **Issues**: GitHub Issues
- **Email**: support@mun-echarikkai.com

## License

MIT License - See LICENSE file for details
