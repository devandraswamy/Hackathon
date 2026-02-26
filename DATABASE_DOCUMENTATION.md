# Database Documentation

## Overview

Mun-Echarikkai uses SQLAlchemy ORM with support for SQLite (development) and PostgreSQL/MySQL (production).

## Database Schema

### Tables

#### 1. **users**
Stores user accounts and API keys.

| Column | Type | Description |
|--------|------|-------------|
| id | Integer | Primary key |
| username | String(50) | Unique username |
| email | String(100) | Unique email |
| api_key | String(100) | Unique API key for authentication |
| rate_limit | Integer | Requests per hour limit (default: 100) |
| is_active | Boolean | Account status |
| created_at | DateTime | Account creation timestamp |
| updated_at | DateTime | Last update timestamp |

**Relationships:**
- One-to-Many with `assessments`
- One-to-Many with `api_logs`

---

#### 2. **assessments**
Stores risk assessment records.

| Column | Type | Description |
|--------|------|-------------|
| id | Integer | Primary key |
| assessment_id | String(36) | Unique UUID |
| user_id | Integer | Foreign key to users |
| query | Text | User's agricultural query |
| language | String(5) | Language code (en/ta/hi) |
| latitude | Float | Optional location latitude |
| longitude | Float | Optional location longitude |
| entities | JSON | Extracted entities |
| risk_score | Integer | Risk score (1-10) |
| confidence_level | String(20) | Confidence (high/medium/low) |
| risk_categories | JSON | List of risk categories |
| high_risks | JSON | List of high-priority risks |
| medium_risks | JSON | List of medium-priority risks |
| mitigation_actions | JSON | List of recommended actions |
| weather_data | JSON | Weather information |
| market_data | JSON | Market information |
| processing_time | Float | Processing time in seconds |
| assessment_type | String(20) | Type (complete/quick) |
| created_at | DateTime | Assessment timestamp |

---

#### 3. **api_logs**
Logs all API requests for monitoring and analytics.

| Column | Type | Description |
|--------|------|-------------|
| id | Integer | Primary key |
| user_id | Integer | Foreign key to users |
| endpoint | String(100) | API endpoint called |
| method | String(10) | HTTP method (GET/POST) |
| request_data | JSON | Request payload |
| status_code | Integer | HTTP status code |
| response_time | Float | Response time in seconds |
| success | Boolean | Request success status |
| error_message | Text | Error message if failed |
| ip_address | String(50) | Client IP address |
| user_agent | String(200) | Client user agent |
| timestamp | DateTime | Request timestamp |

---

#### 4. **crop_knowledge**
Caches crop information for faster lookups.

| Column | Type | Description |
|--------|------|-------------|
| id | Integer | Primary key |
| crop_name | String(50) | Unique crop name |
| season | String(100) | Growing season |
| water_requirement | String(20) | Water needs |
| temperature_range | String(50) | Optimal temperature |
| price_range | String(50) | Market price range |
| demand | String(20) | Market demand level |
| common_pests | JSON | List of common pests |
| common_diseases | JSON | List of common diseases |
| best_practices | JSON | AI-generated best practices |
| risk_factors | JSON | AI-generated risk factors |
| source | String(20) | Data source (static/ai_generated) |
| last_updated | DateTime | Last update timestamp |
| access_count | Integer | Number of times accessed |

---

#### 5. **weather_cache**
Caches weather data to reduce API calls.

| Column | Type | Description |
|--------|------|-------------|
| id | Integer | Primary key |
| latitude | Float | Location latitude |
| longitude | Float | Location longitude |
| temperature | Float | Temperature in Celsius |
| humidity | Float | Humidity percentage |
| wind_speed | Float | Wind speed in km/h |
| precipitation | Float | Precipitation in mm |
| conditions | String(100) | Weather description |
| weather_code | Integer | WMO weather code |
| fetched_at | DateTime | Fetch timestamp |
| expires_at | DateTime | Cache expiration time |

**Cache Duration:** 1 hour

---

#### 6. **analytics**
Stores daily analytics and statistics.

| Column | Type | Description |
|--------|------|-------------|
| id | Integer | Primary key |
| date | DateTime | Analytics date |
| total_requests | Integer | Total API requests |
| successful_requests | Integer | Successful requests |
| failed_requests | Integer | Failed requests |
| total_assessments | Integer | Total assessments |
| quick_assessments | Integer | Quick assessments |
| complete_assessments | Integer | Complete assessments |
| avg_response_time | Float | Average response time |
| max_response_time | Float | Maximum response time |
| min_response_time | Float | Minimum response time |
| top_crops | JSON | Most queried crops |
| high_risk_count | Integer | High risk assessments |
| medium_risk_count | Integer | Medium risk assessments |
| low_risk_count | Integer | Low risk assessments |
| created_at | DateTime | Record creation time |

---

## Setup

### 1. Initialize Database

```bash
# Install dependencies
pip install sqlalchemy alembic

# Initialize database and create tables
python init_database.py
```

This will:
- Create all database tables
- Load crop data from JSON
- Create demo users with API keys
- Display database statistics

### 2. Database Configuration

**SQLite (Development):**
```python
DATABASE_URL = "sqlite:///./mun_echarikkai.db"
```

**PostgreSQL (Production):**
```bash
export DATABASE_URL="postgresql://user:password@localhost/mun_echarikkai"
```

**MySQL (Production):**
```bash
export DATABASE_URL="mysql+pymysql://user:password@localhost/mun_echarikkai"
```

---

## CRUD Operations

### User Management

```python
from database import get_db_context, crud

# Create user
with get_db_context() as db:
    user = crud.create_user(
        db=db,
        username="farmer1",
        email="farmer1@example.com",
        rate_limit=100
    )
    print(f"API Key: {user.api_key}")

# Get user by API key
with get_db_context() as db:
    user = crud.get_user_by_api_key(db, "api_key_here")

# Update rate limit
with get_db_context() as db:
    user = crud.update_user_rate_limit(db, user_id=1, rate_limit=200)

# Deactivate user
with get_db_context() as db:
    user = crud.deactivate_user(db, user_id=1)
```

### Assessment Management

```python
# Create assessment
with get_db_context() as db:
    assessment = crud.create_assessment(
        db=db,
        user_id=1,
        query="rice cultivation",
        language="en",
        entities={"crop": "rice"},
        risk_score=6,
        confidence_level="high",
        risk_categories=["weather_risk"],
        high_risks=["Risk 1"],
        medium_risks=["Risk 2"],
        mitigation_actions=["Action 1"],
        weather_data={},
        market_data={},
        processing_time=2.5,
        assessment_type="complete"
    )

# Get user's assessments
with get_db_context() as db:
    assessments = crud.get_user_assessments(db, user_id=1, limit=10)

# Get recent assessments
with get_db_context() as db:
    recent = crud.get_recent_assessments(db, days=7)
```

### Crop Knowledge

```python
# Add/update crop
with get_db_context() as db:
    crop = crud.create_or_update_crop(
        db=db,
        crop_name="quinoa",
        season="Year-round",
        water_requirement="low",
        temperature_range="15-20°C",
        price_range="₹8000-12000/quintal",
        demand="growing",
        common_pests=["aphids"],
        common_diseases=["downy mildew"],
        source="ai_generated"
    )

# Get crop
with get_db_context() as db:
    crop = crud.get_crop(db, "rice")
```

### Weather Caching

```python
# Cache weather
with get_db_context() as db:
    weather = crud.cache_weather(
        db=db,
        latitude=11.6643,
        longitude=78.1460,
        temperature=28.5,
        humidity=65,
        wind_speed=12.5,
        precipitation=0,
        conditions="partly cloudy",
        weather_code=2,
        cache_duration_hours=1
    )

# Get cached weather
with get_db_context() as db:
    cached = crud.get_cached_weather(db, 11.6643, 78.1460)
```

---

## Migrations (Alembic)

### Initialize Alembic

```bash
alembic init alembic
```

### Create Migration

```bash
alembic revision --autogenerate -m "Add new column"
```

### Apply Migration

```bash
alembic upgrade head
```

### Rollback Migration

```bash
alembic downgrade -1
```

---

## Performance Optimization

### Indexes

All frequently queried columns have indexes:
- `users.api_key`
- `users.username`
- `users.email`
- `assessments.assessment_id`
- `assessments.user_id`
- `assessments.created_at`
- `api_logs.user_id`
- `api_logs.endpoint`
- `api_logs.timestamp`
- `crop_knowledge.crop_name`
- `weather_cache.fetched_at`
- `analytics.date`

### Connection Pooling

**PostgreSQL/MySQL:**
```python
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    pool_size=10,
    max_overflow=20
)
```

### Query Optimization

- Use `select_related` for foreign keys
- Limit result sets with pagination
- Use database-level aggregations
- Cache frequently accessed data

---

## Backup and Restore

### SQLite Backup

```bash
# Backup
cp mun_echarikkai.db mun_echarikkai_backup.db

# Restore
cp mun_echarikkai_backup.db mun_echarikkai.db
```

### PostgreSQL Backup

```bash
# Backup
pg_dump mun_echarikkai > backup.sql

# Restore
psql mun_echarikkai < backup.sql
```

---

## Monitoring

### Database Statistics

```python
from database import get_db_context
from database.models import User, Assessment, APILog

with get_db_context() as db:
    print(f"Users: {db.query(User).count()}")
    print(f"Assessments: {db.query(Assessment).count()}")
    print(f"API Logs: {db.query(APILog).count()}")
```

### Analytics Query

```python
from database import get_db_context, crud

with get_db_context() as db:
    analytics = crud.get_analytics(db, days=7)
    for day in analytics:
        print(f"{day.date}: {day.total_requests} requests")
```

---

## Security Best Practices

1. **Never commit database files** - Added to `.gitignore`
2. **Use environment variables** for database URLs
3. **Encrypt sensitive data** in production
4. **Regular backups** - Automated daily backups
5. **Access control** - Limit database user permissions
6. **SQL injection prevention** - SQLAlchemy ORM handles this
7. **Connection encryption** - Use SSL for production databases

---

## Troubleshooting

### Database Locked (SQLite)

```python
# Increase timeout
engine = create_engine(
    "sqlite:///./mun_echarikkai.db",
    connect_args={"timeout": 30}
)
```

### Connection Pool Exhausted

```python
# Increase pool size
engine = create_engine(
    DATABASE_URL,
    pool_size=20,
    max_overflow=40
)
```

### Slow Queries

```python
# Enable SQL logging
engine = create_engine(DATABASE_URL, echo=True)
```

---

## Production Deployment

### Recommended Setup

1. **PostgreSQL** for production database
2. **Connection pooling** with PgBouncer
3. **Read replicas** for analytics queries
4. **Automated backups** every 6 hours
5. **Monitoring** with Prometheus/Grafana
6. **Database migrations** with Alembic
7. **SSL connections** for security

### Environment Variables

```bash
export DATABASE_URL="postgresql://user:pass@host:5432/db"
export DB_POOL_SIZE=20
export DB_MAX_OVERFLOW=40
export DB_POOL_TIMEOUT=30
```

---

## Support

For database issues:
- Check logs: `tail -f api.log`
- Verify connection: `python -c "from database import engine; print(engine.url)"`
- Reset database: `python init_database.py` (caution: deletes all data)
