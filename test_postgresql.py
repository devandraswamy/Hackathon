"""
Test PostgreSQL database connection and setup.
"""
from database.database import engine, init_db, get_db_context
from database import crud
from sqlalchemy import text
import sys


def test_connection():
    """Test database connection."""
    print("=" * 60)
    print("Testing PostgreSQL Connection")
    print("=" * 60)
    
    try:
        with engine.connect() as conn:
            result = conn.execute(text("SELECT version();"))
            version = result.fetchone()[0]
            print(f"✅ Connected to PostgreSQL")
            print(f"📊 Version: {version[:50]}...")
            return True
    except Exception as e:
        print(f"❌ Connection failed: {e}")
        print("\n💡 Troubleshooting:")
        print("1. Check if PostgreSQL is running")
        print("2. Verify DATABASE_URL in .env file")
        print("3. Ensure database and user exist")
        print("4. Check credentials (username/password)")
        print("\n📖 See POSTGRESQL_SETUP.md for detailed setup instructions")
        return False


def test_database_info():
    """Get database information."""
    print("\n" + "=" * 60)
    print("Database Information")
    print("=" * 60)
    
    try:
        with engine.connect() as conn:
            # Database name
            result = conn.execute(text("SELECT current_database();"))
            db_name = result.fetchone()[0]
            print(f"📁 Database: {db_name}")
            
            # Current user
            result = conn.execute(text("SELECT current_user;"))
            user = result.fetchone()[0]
            print(f"👤 User: {user}")
            
            # Database size
            result = conn.execute(text(
                "SELECT pg_size_pretty(pg_database_size(current_database()));"
            ))
            size = result.fetchone()[0]
            print(f"💾 Size: {size}")
            
            # Connection count
            result = conn.execute(text(
                "SELECT count(*) FROM pg_stat_activity WHERE datname = current_database();"
            ))
            connections = result.fetchone()[0]
            print(f"🔌 Active Connections: {connections}")
            
            return True
    except Exception as e:
        print(f"❌ Failed to get database info: {e}")
        return False


def test_tables():
    """Test table creation and listing."""
    print("\n" + "=" * 60)
    print("Testing Table Creation")
    print("=" * 60)
    
    try:
        # Initialize tables
        init_db()
        
        # List tables
        with engine.connect() as conn:
            result = conn.execute(text("""
                SELECT tablename 
                FROM pg_tables 
                WHERE schemaname = 'public'
                ORDER BY tablename;
            """))
            tables = [row[0] for row in result]
            
            if tables:
                print(f"✅ Created {len(tables)} tables:")
                for table in tables:
                    print(f"   - {table}")
                return True
            else:
                print("⚠️  No tables found")
                return False
                
    except Exception as e:
        print(f"❌ Table creation failed: {e}")
        return False


def test_crud_operations():
    """Test basic CRUD operations."""
    print("\n" + "=" * 60)
    print("Testing CRUD Operations")
    print("=" * 60)
    
    try:
        with get_db_context() as db:
            # Test user creation
            test_user = crud.create_user(
                db,
                username="test_user",
                email="test@example.com"
            )
            print(f"✅ Created user: {test_user.username}")
            print(f"   API Key: {test_user.api_key[:20]}...")
            
            # Test user retrieval
            user = crud.get_user_by_api_key(db, test_user.api_key)
            if user:
                print(f"✅ Retrieved user: {user.username}")
            
            # Test user listing
            users = crud.get_all_users(db)
            print(f"✅ Total users in database: {len(users)}")
            
            return True
            
    except Exception as e:
        print(f"❌ CRUD operations failed: {e}")
        return False


def test_performance():
    """Test database performance."""
    print("\n" + "=" * 60)
    print("Performance Test")
    print("=" * 60)
    
    try:
        import time
        
        with get_db_context() as db:
            # Test query performance
            start = time.time()
            users = crud.get_all_users(db)
            query_time = (time.time() - start) * 1000
            
            print(f"✅ Query time: {query_time:.2f}ms")
            
            if query_time < 100:
                print("   Performance: Excellent")
            elif query_time < 500:
                print("   Performance: Good")
            else:
                print("   Performance: Consider optimization")
            
            return True
            
    except Exception as e:
        print(f"❌ Performance test failed: {e}")
        return False


def main():
    """Run all PostgreSQL tests."""
    print("\n🐘 PostgreSQL Database Tests\n")
    
    results = []
    
    # Test 1: Connection
    results.append(("Connection", test_connection()))
    
    if not results[0][1]:
        print("\n❌ Cannot proceed without database connection")
        print("📖 Please see POSTGRESQL_SETUP.md for setup instructions")
        sys.exit(1)
    
    # Test 2: Database Info
    results.append(("Database Info", test_database_info()))
    
    # Test 3: Tables
    results.append(("Table Creation", test_tables()))
    
    # Test 4: CRUD Operations
    results.append(("CRUD Operations", test_crud_operations()))
    
    # Test 5: Performance
    results.append(("Performance", test_performance()))
    
    # Summary
    print("\n" + "=" * 60)
    print("Test Summary")
    print("=" * 60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASSED" if result else "❌ FAILED"
        print(f"{status}: {test_name}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All PostgreSQL tests passed!")
        print("\n✅ Your database is ready for production use")
        print("\n📝 Next steps:")
        print("   1. Run: python init_database.py (if not already done)")
        print("   2. Start API: python api.py")
        print("   3. Start Web App: streamlit run app.py")
    else:
        print("\n⚠️  Some tests failed")
        print("📖 See POSTGRESQL_SETUP.md for troubleshooting")
        sys.exit(1)


if __name__ == "__main__":
    main()
