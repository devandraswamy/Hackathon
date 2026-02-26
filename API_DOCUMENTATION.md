# Mun-Echarikkai API Documentation

## Overview

Secure, high-performance REST API for agricultural risk assessment with authentication, rate limiting, and caching.

**Base URL:** `http://localhost:8000`

## Authentication

All endpoints require API key authentication via Bearer token in the Authorization header.

```bash
Authorization: Bearer YOUR_API_KEY
```

### Demo API Key
```
demo_key_12345
```

## Rate Limiting

- **100 requests per hour** per API key
- Returns `429 Too Many Requests` when exceeded
- Counter resets every hour

## Endpoints

### 1. Complete Risk Assessment

**POST** `/api/v1/assess`

Full risk assessment with LLM analysis, weather data, and market intelligence.

**Request Body:**
```json
{
  "query": "I want to plant rice in 2 acres near Salem with irrigation",
  "language": "en",
  "latitude": 11.6643,
  "longitude": 78.1460,
  "use_ai_crop": true
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "entities": {
      "crop": "rice",
      "location": "salem",
      "irrigation_status": "yes"
    },
    "weather": {
      "temperature": 28.5,
      "humidity": 65,
      "conditions": "partly cloudy"
    },
    "market": {
      "demand": "high",
      "price_range": "₹2000-3000/quintal"
    },
    "risk_categories": ["weather_risk", "resource_risk"],
    "risk_score": 6,
    "confidence": "high",
    "high_risks": ["Risk 1", "Risk 2"],
    "medium_risks": ["Risk 3"],
    "mitigation": ["Action 1", "Action 2"]
  },
  "metadata": {
    "processing_time": 2.345,
    "language": "en",
    "user": "demo_user",
    "timestamp": "2024-01-15T10:30:00Z"
  }
}
```

**Performance:** ~2-5 seconds (includes LLM call)

---

### 2. Quick Assessment

**POST** `/api/v1/quick-assess`

Fast assessment without LLM (rule-based only).

**Request Body:**
```json
{
  "query": "Planning to grow cotton in 5 acres",
  "language": "en"
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "entities": {
      "crop": "cotton"
    },
    "missing_fields": ["location", "irrigation_status"],
    "risk_categories": ["operational_risk"],
    "risk_score": 5,
    "questions": [
      "What is your location?",
      "Do you have irrigation?"
    ]
  },
  "metadata": {
    "processing_time": 0.123,
    "language": "en",
    "user": "demo_user",
    "timestamp": "2024-01-15T10:30:00Z"
  }
}
```

**Performance:** ~100-200ms (no LLM)

---

### 3. Crop Knowledge

**GET** `/api/v1/crop/{crop}?use_ai=true`

Get comprehensive crop information (cached).

**Example:**
```bash
GET /api/v1/crop/rice?use_ai=true
```

**Response:**
```json
{
  "success": true,
  "data": {
    "crop": "rice",
    "season": "Kharif (June-November)",
    "water_requirement": "high",
    "temperature_range": "20-35°C",
    "price_range": "₹2000-3000/quintal",
    "demand": "high",
    "common_pests": ["stem borer", "leaf folder"],
    "common_diseases": ["blast", "bacterial blight"],
    "available": true,
    "source": "static"
  },
  "metadata": {
    "processing_time": 0.005,
    "user": "demo_user",
    "timestamp": "2024-01-15T10:30:00Z"
  }
}
```

**Performance:** ~5-10ms (cached)

---

### 4. Weather Data

**POST** `/api/v1/weather`

Get current weather data (cached).

**Request Body:**
```json
{
  "latitude": 11.6643,
  "longitude": 78.1460
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "temperature": 28.5,
    "humidity": 65,
    "wind_speed": 12.5,
    "precipitation": 0,
    "weather_code": 2,
    "conditions": "partly cloudy",
    "latitude": 11.6643,
    "longitude": 78.1460
  },
  "metadata": {
    "processing_time": 0.008,
    "user": "demo_user",
    "timestamp": "2024-01-15T10:30:00Z"
  }
}
```

**Performance:** ~5-10ms (cached)

---

### 5. Health Check

**GET** `/health`

Check API health status (no authentication required).

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2024-01-15T10:30:00Z",
  "version": "1.0.0"
}
```

---

## Error Responses

### 401 Unauthorized
```json
{
  "success": false,
  "error": {
    "code": 401,
    "message": "Invalid API key"
  },
  "metadata": {
    "timestamp": "2024-01-15T10:30:00Z"
  }
}
```

### 429 Rate Limit Exceeded
```json
{
  "success": false,
  "error": {
    "code": 429,
    "message": "Rate limit exceeded. Maximum 100 requests per hour."
  },
  "metadata": {
    "timestamp": "2024-01-15T10:30:00Z"
  }
}
```

### 500 Internal Server Error
```json
{
  "success": false,
  "error": {
    "code": 500,
    "message": "Assessment failed: [error details]"
  },
  "metadata": {
    "timestamp": "2024-01-15T10:30:00Z"
  }
}
```

---

## Client Examples

### Python
```python
import requests

API_KEY = "demo_key_12345"
BASE_URL = "http://localhost:8000"

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

# Complete assessment
response = requests.post(
    f"{BASE_URL}/api/v1/assess",
    headers=headers,
    json={
        "query": "I want to plant rice in 2 acres near Salem",
        "language": "en",
        "latitude": 11.6643,
        "longitude": 78.1460
    }
)

data = response.json()
print(f"Risk Score: {data['data']['risk_score']}")
print(f"Processing Time: {data['metadata']['processing_time']}s")
```

### cURL
```bash
curl -X POST "http://localhost:8000/api/v1/assess" \
  -H "Authorization: Bearer demo_key_12345" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "I want to plant rice in 2 acres near Salem",
    "language": "en",
    "latitude": 11.6643,
    "longitude": 78.1460
  }'
```

### JavaScript (Fetch)
```javascript
const API_KEY = "demo_key_12345";
const BASE_URL = "http://localhost:8000";

async function assessRisk(query) {
  const response = await fetch(`${BASE_URL}/api/v1/assess`, {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${API_KEY}`,
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({
      query: query,
      language: 'en',
      latitude: 11.6643,
      longitude: 78.1460
    })
  });
  
  const data = await response.json();
  console.log('Risk Score:', data.data.risk_score);
  console.log('Processing Time:', data.metadata.processing_time);
}

assessRisk("I want to plant rice in 2 acres near Salem");
```

---

## Performance Optimization

### Caching
- **Crop Knowledge**: LRU cache (100 entries)
- **Weather Data**: LRU cache (100 entries)
- Cache hit: ~5-10ms response time
- Cache miss: ~100-500ms (API call)

### Response Times
- Quick Assessment: 100-200ms
- Crop Knowledge (cached): 5-10ms
- Weather (cached): 5-10ms
- Complete Assessment: 2-5 seconds (LLM call)

### Best Practices
1. Use `/quick-assess` for initial validation
2. Cache crop and weather data on client side
3. Batch requests when possible
4. Use appropriate timeout values (5-10s for LLM endpoints)

---

## Security Features

✅ **API Key Authentication** - Bearer token required
✅ **Rate Limiting** - 100 requests/hour per key
✅ **Input Validation** - Pydantic models
✅ **CORS Protection** - Configurable origins
✅ **Error Handling** - Secure error messages
✅ **Request Logging** - Audit trail

---

## Interactive Documentation

Visit these URLs when API is running:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

---

## Running the API

```bash
# Install dependencies
pip install fastapi uvicorn pydantic pyjwt

# Run the API
python api.py

# Or with uvicorn
uvicorn api:app --host 0.0.0.0 --port 8000 --reload
```

---

## Production Deployment

### Environment Variables
```bash
export OPENAI_API_KEY="your-key"
export OLLAMA_ENDPOINT="http://localhost:11434/api/generate"
export USE_AI_CROP_KNOWLEDGE="true"
```

### Recommended Setup
- Use Redis for rate limiting
- Use PostgreSQL for API key storage
- Deploy behind Nginx reverse proxy
- Enable HTTPS with SSL certificates
- Use Docker for containerization
- Implement request logging and monitoring

---

## Support

For issues or questions:
- GitHub Issues: [repository-url]
- Email: support@mun-echarikkai.com
- Documentation: http://localhost:8000/docs
