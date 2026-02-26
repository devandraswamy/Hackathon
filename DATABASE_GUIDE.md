# Database Guide - PostgreSQL & SQLite

Complete guide for database setup, configuration, and management in Mun-Echarikkai.

---

## Table of Contents

1. [Overview](#overview)
2. [Quick Start](#quick-start)
3. [PostgreSQL Installation](#postgresql-installation)
4. [Database Setup](#database-setup)
5. [Configuration](#configuration)
6. [Testing](#testing)
7. [Migration from SQLite](#migration-from-sqlite)
8. [Common Operations](#common-operations)
9. [Backup & Restore](#backup--restore)
10. [Performance Tuning](#performance-tuning)
11. [Troubleshooting](#troubleshooting)
12. [Security](#security)
13. [Monitoring](#monitoring)
14. [Quick Reference](#quick-reference)

---

## Overview

Mun-Echarikkai supports two database systems:

- **PostgreSQL** (Recommended for Production)
  - Production-ready, scalable
  - Advanced features (JSON, full-text search)
  - Better concurrent access
  - ACID compliance
  
- **SQLite** (Development)
  - Zero configuration
  - File-based, portable
  - Perfect for development/testing

### Database Schema

**6 Tables:**
1. `users` - API users and authentication
2. `assessments` - Risk assessment history
3. `api_logs` - API request logs
4. `crop_knowledge` - Crop information cache
5. `weather_cache` - Weather data cache (1-hour expiry)
6. `analytics` - Daily statistics

---

## Quick Start

### PostgreSQL (Production)

```bash
# 1. Install PostgreSQL
# See installation section below

# 2. Create database
psql -U postgres
CREATE DATABASE mun_echarikkai;
CREATE USER mun_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE mun_echarikkai TO mun_user;
\c mun_echarikkai
GRANT ALL ON SCHEMA public TO mun_user;
\q

# 3. Configure environment
DATABASE_URL=postgresql://mun_user:your_password@localhost:5432/mun_echarikkai

# 4. Install driver
pip install psycopg2-binary

# 5. Test connection
python test_postgresql.py

# 6. Initialize database
python init_database.py
```

### SQLite (Development)

```bash
# 1. No installation needed (included with Python)

# 2. Configure environment
DATABASE_URL=sqlite:///./mun_echarikkai.db

# 3. Initialize database
python init_database.py
```

---

## PostgreSQL Installation

### Windows

1. **Download PostgreSQL:**
   - Visit: https://www.postgresql.org/download/windows/
   - Download installer (PostgreSQL 15 or 16 recommended)
   - Run installer

2. **During Installation:**
   - Set password for `postgres` superuser (remember this!)
   - Default port: 5432 (keep default)
   - Install pgAdmin 4 (recommended for GUI)

3. **Verify Installation:**
   ```bash
   psql --version
   ```

4. **Add to PATH (if needed):**
   - Add `C:\Program Files\PostgreSQL\15\bin` to system PATH

### Linux (Ubuntu/Debian)

```bash
# Update package list
sudo apt update

# Install PostgreSQL
sudo apt install postgresql postgresql-contrib

# Start PostgreSQL service
sudo systemctl start postgresql
sudo systemctl enable postgresql

# Verify installation
psql --version

# Check status
sudo systemctl status postgresql
```

### macOS

```bash
# Using Homebrew
brew install postgresql@15

# Start PostgreSQL
brew services start postgresql@15

# Verify installation
psql --version

# Check status
brew services list
```

---

## Database Setup

### Create Database and User

#### Windows (Command Prompt/PowerShell)

```bash
# Connect to PostgreSQL
psql -U postgres

# In psql prompt:
CREATE DATABASE mun_echarikkai;
CREATE USER mun_user WITH PASSWORD 'your_secure_password';
GRANT ALL PRIVILEGES ON DATABASE mun_echarikkai TO mun_user;

# Grant schema privileges (PostgreSQL 15+)
\c mun_echarikkai
GRANT ALL ON SCHEMA public TO mun_user;
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO mun_user;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO mun_user;

# Exit psql
\q
```

#### Linux/macOS

```bash
# Switch to postgres user
sudo -u postgres psql

# In psql prompt:
CREATE DATABASE mun_echarikkai;
CREATE USER mun_user WITH PASSWORD 'your_secure_password';
GRANT ALL PRIVILEGES ON DATABASE mun_echarikkai TO mun_user;

# Grant schema privileges
\c mun_echarikkai
GRANT ALL ON SCHEMA public TO mun_user;
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO mun_user;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO mun_user;

# Exit psql
\q
```

### Initialize Tables

```bash
# Install dependencies
pip install -r requirements.txt

# Run initialization script
python init_database.py
```

This creates:
- All 6 tables with proper schema
- Demo users with API keys
- Initial crop knowledge data

---

## Configuration

### Environment Variables

Create or update `.env` file:

```env
# PostgreSQL (Production)
DATABASE_URL=postgresql://mun_user:password@localhost:5432/mun_echarikkai

# SQLite (Development)
# DATABASE_URL=sqlite:///./mun_echarikkai.db

# OpenAI API Key
OPENAI_API_KEY=your-openai-api-key

# Ollama Configuration
OLLAMA_ENDPOINT=http://localhost:11434/api/generate
OLLAMA_MODEL=llama2

# AI Features
USE_AI_CROP_KNOWLEDGE=true
```

### Connection String Format

**PostgreSQL:**
```
postgresql://username:password@host:port/database_name
```

**Examples:**
```env
# Local
DATABASE_URL=postgresql://mun_user:password@localhost:5432/mun_echarikkai

# Remote
DATABASE_URL=postgresql://mun_user:password@db.example.com:5432/mun_echarikkai

# With SSL
DATABASE_URL=postgresql://mun_user:password@db.example.com:5432/mun_echarikkai?sslmode=require

# Custom port
DATABASE_URL=postgresql://mun_user:password@localhost:5433/mun_echarikkai
```

### Connection Pool Settings

In `database/database.py`:

```python
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,      # Verify connections before using
    pool_size=10,            # Number of connections to maintain
    max_overflow=20,         # Max connections beyond pool_size
    pool_recycle=3600,       # Recycle connections after 1 hour
    echo=False               # Set to True for SQL logging
)
```

**Adjust for your needs:**
- `pool_size`: Increase for high-traffic (default: 10)
- `max_overflow`: Maximum burst connections (default: 20)
- `pool_recycle`: Prevent stale connections (default: 3600s)

---

## Testing

### Test PostgreSQL Connection

```bash
python test_postgresql.py
```

**Expected Output:**
```
🐘 PostgreSQL Database Tests

============================================================
Testing PostgreSQL Connection
============================================================
✅ Connected to PostgreSQL
📊 Version: PostgreSQL 15.x...

============================================================
Database Information
============================================================
📁 Database: mun_echarikkai
👤 User: mun_user
💾 Size: 8192 bytes
🔌 Active Connections: 1

============================================================
Testing Table Creation
============================================================
✅ Created 6 tables:
   - analytics
   - api_logs
   - assessments
   - crop_knowledge
   - users
   - weather_cache

============================================================
Testing CRUD Operations
============================================================
✅ Created user: test_user
✅ Retrieved user: test_user
✅ Total users in database: 1

============================================================
Performance Test
============================================================
✅ Query time: 2.45ms
   Performance: Excellent

============================================================
Test Summary
============================================================
✅ PASSED: Connection
✅ PASSED: Database Info
✅ PASSED: Table Creation
✅ PASSED: CRUD Operations
✅ PASSED: Performance

Total: 5/5 tests passed

🎉 All PostgreSQL tests passed!
```

### Manual Connection Test

```python
from database.database import engine
from sqlalchemy import text

# Test connection
try:
    with engine.connect() as conn:
        result = conn.execute(text("SELECT version();"))
        version = result.fetchone()[0]
        print(f"✅ Connected: {version}")
except Exception as e:
    print(f"❌ Failed: {e}")
```

---

## Migration from SQLite

### Option 1: Fresh Start (Recommended)

```bash
# 1. Backup SQLite data (optional)
cp mun_echarikkai.db mun_echarikkai.db.backup

# 2. Update .env to PostgreSQL
DATABASE_URL=postgresql://mun_user:password@localhost:5432/mun_echarikkai

# 3. Install PostgreSQL driver
pip install psycopg2-binary

# 4. Initialize PostgreSQL
python init_database.py
```

### Option 2: Manual Export/Import

```bash
# Export from SQLite
sqlite3 mun_echarikkai.db .dump > data_dump.sql

# Import to PostgreSQL (requires manual editing)
psql -U mun_user -d mun_echarikkai < data_dump.sql
```

### Option 3: Use pgloader

```bash
# Install pgloader
# Ubuntu/Debian
sudo apt install pgloader

# macOS
brew install pgloader

# Migrate
pgloader sqlite://mun_echarikkai.db postgresql://mun_user:password@localhost/mun_echarikkai
```

---

## Common Operations

### PostgreSQL Commands

```bash
# Connect to database
psql -U mun_user -d mun_echarikkai

# List databases
\l

# List tables
\dt

# Describe table
\d users
\d assessments

# View table data
SELECT * FROM users;
SELECT * FROM assessments LIMIT 10;

# Count records
SELECT COUNT(*) FROM users;
SELECT COUNT(*) FROM assessments;

# Exit psql
\q
```

### Python Operations

#### Using Context Manager

```python
from database import get_db_context, crud

# Create user
with get_db_context() as db:
    user = crud.create_user(db, username="john", email="john@example.com")
    print(f"Created: {user.username}")
    print(f"API Key: {user.api_key}")

# Get user by API key
with get_db_context() as db:
    user = crud.get_user_by_api_key(db, "your-api-key")
    if user:
        print(f"User: {user.username}")

# List all users
with get_db_context() as db:
    users = crud.get_all_users(db)
    for user in users:
        print(f"{user.username}: {user.email}")
```

#### Using Dependency Injection (FastAPI)

```python
from fastapi import Depends
from database import get_db

@app.get("/users")
def list_users(db: Session = Depends(get_db)):
    users = crud.get_all_users(db)
    return {"users": [u.username for u in users]}
```

---

## Backup & Restore

### Backup Database

```bash
# Full backup (custom format)
pg_dump -U mun_user -d mun_echarikkai -F c -f backup.dump

# SQL format backup
pg_dump -U mun_user -d mun_echarikkai > backup.sql

# Compressed backup
pg_dump -U mun_user -d mun_echarikkai | gzip > backup.sql.gz

# Backup specific tables
pg_dump -U mun_user -d mun_echarikkai -t users -t assessments > backup_tables.sql
```

### Restore Database

```bash
# From custom format
pg_restore -U mun_user -d mun_echarikkai backup.dump

# From SQL format
psql -U mun_user -d mun_echarikkai < backup.sql

# From compressed backup
gunzip -c backup.sql.gz | psql -U mun_user -d mun_echarikkai
```

### Automated Backups (Linux/macOS)

Create `backup_db.sh`:

```bash
#!/bin/bash
BACKUP_DIR="/path/to/backups"
DATE=$(date +%Y%m%d_%H%M%S)
pg_dump -U mun_user -d mun_echarikkai -F c -f "$BACKUP_DIR/backup_$DATE.dump"
# Keep only last 7 days
find $BACKUP_DIR -name "backup_*.dump" -mtime +7 -delete
```

Add to crontab:
```bash
# Daily backup at 2 AM
0 2 * * * /path/to/backup_db.sh
```

---

## Performance Tuning

### PostgreSQL Configuration

Edit `postgresql.conf`:

```conf
# Memory settings
shared_buffers = 256MB              # 25% of RAM
effective_cache_size = 1GB          # 50-75% of RAM
work_mem = 16MB                     # Per operation
maintenance_work_mem = 128MB        # For VACUUM, CREATE INDEX

# Connection settings
max_connections = 100

# Write-ahead log
wal_buffers = 16MB
checkpoint_completion_target = 0.9

# Query planner
random_page_cost = 1.1              # For SSD
effective_io_concurrency = 200      # For SSD
```

Restart PostgreSQL after changes:
```bash
# Windows
net stop postgresql-x64-15
net start postgresql-x64-15

# Linux
sudo systemctl restart postgresql

# macOS
brew services restart postgresql@15
```

### Indexes

```sql
-- Add indexes on frequently queried columns
CREATE INDEX idx_users_api_key ON users(api_key);
CREATE INDEX idx_assessments_user_id ON assessments(user_id);
CREATE INDEX idx_assessments_created_at ON assessments(created_at);
CREATE INDEX idx_api_logs_created_at ON api_logs(created_at);
CREATE INDEX idx_weather_cache_expires_at ON weather_cache(expires_at);

-- Check index usage
SELECT schemaname, tablename, indexname, idx_scan
FROM pg_stat_user_indexes
ORDER BY idx_scan;
```

### Query Optimization

```sql
-- Use EXPLAIN to analyze queries
EXPLAIN ANALYZE SELECT * FROM assessments WHERE user_id = 1;

-- Add LIMIT to large queries
SELECT * FROM api_logs ORDER BY created_at DESC LIMIT 100;

-- Use appropriate WHERE clauses
SELECT * FROM assessments WHERE created_at > NOW() - INTERVAL '7 days';
```

### Vacuum

```sql
-- Regular vacuum (reclaim storage)
VACUUM ANALYZE;

-- Full vacuum (requires exclusive lock)
VACUUM FULL;

-- Auto-vacuum settings in postgresql.conf
autovacuum = on
autovacuum_vacuum_scale_factor = 0.1
autovacuum_analyze_scale_factor = 0.05
```

---

## Troubleshooting

### Connection Refused

**Problem:** `psql: error: connection to server at "localhost", port 5432 failed`

**Solutions:**

1. Check if PostgreSQL is running:
   ```bash
   # Windows
   sc query postgresql-x64-15
   
   # Linux
   sudo systemctl status postgresql
   
   # macOS
   brew services list
   ```

2. Start PostgreSQL:
   ```bash
   # Windows
   net start postgresql-x64-15
   
   # Linux
   sudo systemctl start postgresql
   
   # macOS
   brew services start postgresql@15
   ```

3. Check port:
   ```bash
   # Linux/macOS
   sudo netstat -plnt | grep 5432
   
   # Windows
   netstat -an | findstr 5432
   ```

### Authentication Failed

**Problem:** `FATAL: password authentication failed for user "mun_user"`

**Solutions:**

1. Verify password in `.env` file

2. Reset user password:
   ```sql
   psql -U postgres
   ALTER USER mun_user WITH PASSWORD 'new_password';
   \q
   ```

3. Check `pg_hba.conf`:
   ```conf
   # Allow password authentication
   host    all    all    127.0.0.1/32    md5
   ```

### Permission Denied

**Problem:** `permission denied for schema public`

**Solution:**
```sql
\c mun_echarikkai
GRANT ALL ON SCHEMA public TO mun_user;
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO mun_user;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO mun_user;
```

### Port Already in Use

**Problem:** Port 5432 is already in use

**Solutions:**

1. Change PostgreSQL port in `postgresql.conf`:
   ```conf
   port = 5433
   ```

2. Update DATABASE_URL:
   ```env
   DATABASE_URL=postgresql://mun_user:password@localhost:5433/mun_echarikkai
   ```

### Connection Pool Exhausted

**Problem:** `QueuePool limit of size X overflow Y reached`

**Solutions:**

1. Increase pool size in `database/database.py`:
   ```python
   pool_size=20,
   max_overflow=40
   ```

2. Check for connection leaks

3. Ensure connections are properly closed

### Slow Queries

**Problem:** Queries taking too long

**Solutions:**

1. Analyze query:
   ```sql
   EXPLAIN ANALYZE SELECT * FROM assessments WHERE user_id = 1;
   ```

2. Add indexes:
   ```sql
   CREATE INDEX idx_assessments_user_id ON assessments(user_id);
   ```

3. Update statistics:
   ```sql
   ANALYZE assessments;
   ```

---

## Security

### Best Practices

1. **Use Strong Passwords:**
   ```bash
   # Generate secure password
   openssl rand -base64 32
   ```

2. **Restrict Network Access:**
   
   Edit `pg_hba.conf`:
   ```conf
   # Allow only local connections
   host    mun_echarikkai    mun_user    127.0.0.1/32    md5
   
   # For remote access (use with caution)
   host    mun_echarikkai    mun_user    10.0.0.0/8      md5
   ```

3. **Use SSL Connections:**
   ```env
   DATABASE_URL=postgresql://mun_user:password@localhost:5432/mun_echarikkai?sslmode=require
   ```

4. **Limit User Permissions:**
   ```sql
   -- Revoke unnecessary permissions
   REVOKE ALL ON DATABASE mun_echarikkai FROM public;
   
   -- Grant specific permissions
   GRANT SELECT, INSERT, UPDATE ON ALL TABLES IN SCHEMA public TO mun_user;
   ```

5. **Regular Backups:**
   - Set up automated daily backups
   - Test restore procedures regularly

6. **Keep PostgreSQL Updated:**
   ```bash
   # Check version
   psql --version
   
   # Update (Linux)
   sudo apt update && sudo apt upgrade postgresql
   ```

### Change User Password

```sql
ALTER USER mun_user WITH PASSWORD 'new_secure_password';
```

### Audit Logging

Enable in `postgresql.conf`:
```conf
logging_collector = on
log_directory = 'pg_log'
log_filename = 'postgresql-%Y-%m-%d_%H%M%S.log'
log_statement = 'all'
log_connections = on
log_disconnections = on
```

---

## Monitoring

### Database Size

```sql
-- Database size
SELECT pg_size_pretty(pg_database_size('mun_echarikkai'));

-- Table sizes
SELECT 
    schemaname,
    tablename,
    pg_size_pretty(pg_total_relation_size(schemaname||'.'||tablename)) AS size
FROM pg_tables
WHERE schemaname = 'public'
ORDER BY pg_total_relation_size(schemaname||'.'||tablename) DESC;
```

### Active Connections

```sql
-- Connection count
SELECT count(*) FROM pg_stat_activity;

-- Active queries
SELECT 
    pid,
    usename,
    application_name,
    client_addr,
    state,
    query
FROM pg_stat_activity
WHERE datname = 'mun_echarikkai';
```

### Performance Metrics

```sql
-- Cache hit ratio (should be > 90%)
SELECT 
    sum(heap_blks_read) as heap_read,
    sum(heap_blks_hit) as heap_hit,
    sum(heap_blks_hit) / (sum(heap_blks_hit) + sum(heap_blks_read)) as ratio
FROM pg_statio_user_tables;

-- Index usage
SELECT 
    schemaname,
    tablename,
    indexname,
    idx_scan,
    idx_tup_read,
    idx_tup_fetch
FROM pg_stat_user_indexes
ORDER BY idx_scan DESC;
```

### Useful Queries

```sql
-- Recent assessments
SELECT 
    u.username,
    a.query,
    a.risk_score,
    a.created_at
FROM assessments a
JOIN users u ON a.user_id = u.id
ORDER BY a.created_at DESC
LIMIT 10;

-- User activity
SELECT 
    u.username,
    COUNT(a.id) as assessment_count,
    AVG(a.risk_score) as avg_risk_score
FROM users u
LEFT JOIN assessments a ON u.id = a.user_id
GROUP BY u.username
ORDER BY assessment_count DESC;

-- API usage statistics
SELECT 
    endpoint,
    COUNT(*) as request_count,
    AVG(response_time) as avg_response_time,
    MAX(response_time) as max_response_time
FROM api_logs
WHERE created_at > NOW() - INTERVAL '24 hours'
GROUP BY endpoint
ORDER BY request_count DESC;

-- Cache hit rate
SELECT 
    COUNT(*) as cached_items,
    COUNT(*) FILTER (WHERE expires_at > NOW()) as valid_cache,
    COUNT(*) FILTER (WHERE expires_at <= NOW()) as expired_cache
FROM weather_cache;
```

---

## Quick Reference

### Setup Commands

```bash
# Test connection
python test_postgresql.py

# Initialize database
python init_database.py

# Test API
python test_api.py
```

### PostgreSQL Commands

```bash
# Connect
psql -U mun_user -d mun_echarikkai

# List databases
\l

# List tables
\dt

# Describe table
\d users

# View data
SELECT * FROM users;

# Exit
\q
```

### Backup Commands

```bash
# Backup
pg_dump -U mun_user -d mun_echarikkai -F c -f backup.dump

# Restore
pg_restore -U mun_user -d mun_echarikkai backup.dump
```

### Monitoring Commands

```bash
# Database size
psql -U mun_user -d mun_echarikkai -c "SELECT pg_size_pretty(pg_database_size('mun_echarikkai'));"

# Active connections
psql -U mun_user -d mun_echarikkai -c "SELECT count(*) FROM pg_stat_activity WHERE datname = 'mun_echarikkai';"

# Table sizes
psql -U mun_user -d mun_echarikkai -c "SELECT tablename, pg_size_pretty(pg_total_relation_size(schemaname||'.'||tablename)) AS size FROM pg_tables WHERE schemaname = 'public' ORDER BY pg_total_relation_size(schemaname||'.'||tablename) DESC;"
```

---

## Resources

### Documentation
- PostgreSQL: https://www.postgresql.org/docs/
- SQLAlchemy: https://docs.sqlalchemy.org/
- psycopg2: https://www.psycopg.org/docs/

### Tools
- pgAdmin: https://www.pgadmin.org/
- DBeaver: https://dbeaver.io/
- DataGrip: https://www.jetbrains.com/datagrip/

### Related Files
- `DATABASE_GUIDE.md` - Complete database setup and management guide
- `DATABASE_DOCUMENTATION.md` - Schema documentation
- `SETUP_GUIDE.md` - General setup guide

---

## Support

For issues:
1. Run: `python test_postgresql.py`
2. Check PostgreSQL logs
3. Verify `.env` configuration
4. Review troubleshooting section above

---

**Last Updated:** 2026-02-25
**Version:** 1.2.0
