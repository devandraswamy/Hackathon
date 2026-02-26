"""
Initialize database with tables and demo data.
"""
from database import init_db, get_db_context, crud
from database.models import User
import json
from pathlib import Path


def load_crop_data_to_db():
    """Load crop data from JSON to database."""
    print("\n📦 Loading crop knowledge to database...")
    
    crop_file = Path("data/crop_knowledge.json")
    if not crop_file.exists():
        print("⚠️  Crop knowledge file not found")
        return
    
    with open(crop_file, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    crops_data = data.get("crops", {})
    
    with get_db_context() as db:
        for crop_name, crop_info in crops_data.items():
            crud.create_or_update_crop(
                db=db,
                crop_name=crop_name,
                season=crop_info.get("season", "N/A"),
                water_requirement=crop_info.get("water_requirement", "unknown"),
                temperature_range=crop_info.get("temperature_range", "N/A"),
                price_range=crop_info.get("price_range", "N/A"),
                demand=crop_info.get("demand", "unknown"),
                common_pests=crop_info.get("common_pests", []),
                common_diseases=crop_info.get("common_diseases", []),
                source="static"
            )
            print(f"  ✓ Loaded: {crop_name}")
    
    print(f"✓ Loaded {len(crops_data)} crops to database")


def create_demo_users():
    """Create demo users with API keys."""
    print("\n👥 Creating demo users...")
    
    demo_users = [
        {"username": "demo_user", "email": "demo@example.com", "rate_limit": 100},
        {"username": "test_user", "email": "test@example.com", "rate_limit": 50},
        {"username": "admin_user", "email": "admin@example.com", "rate_limit": 1000},
    ]
    
    with get_db_context() as db:
        for user_data in demo_users:
            # Check if user exists
            existing = crud.get_user_by_username(db, user_data["username"])
            if existing:
                print(f"  ⚠️  User '{user_data['username']}' already exists")
                print(f"     API Key: {existing.api_key}")
                continue
            
            user = crud.create_user(
                db=db,
                username=user_data["username"],
                email=user_data["email"],
                rate_limit=user_data["rate_limit"]
            )
            
            print(f"  ✓ Created: {user.username}")
            print(f"     Email: {user.email}")
            print(f"     API Key: {user.api_key}")
            print(f"     Rate Limit: {user.rate_limit} requests/hour")


def show_database_info():
    """Show database statistics."""
    print("\n📊 Database Statistics:")
    
    with get_db_context() as db:
        user_count = db.query(User).count()
        from database.models import CropKnowledge, Assessment
        crop_count = db.query(CropKnowledge).count()
        assessment_count = db.query(Assessment).count()
        
        print(f"  Users: {user_count}")
        print(f"  Crops: {crop_count}")
        print(f"  Assessments: {assessment_count}")


def main():
    """Main initialization function."""
    print("=" * 60)
    print("Mun-Echarikkai Database Initialization")
    print("=" * 60)
    
    # Initialize database tables
    print("\n🗄️  Initializing database tables...")
    init_db()
    
    # Load crop data
    load_crop_data_to_db()
    
    # Create demo users
    create_demo_users()
    
    # Show statistics
    show_database_info()
    
    print("\n" + "=" * 60)
    print("✓ Database initialization complete!")
    print("=" * 60)
    
    print("\n📝 Next Steps:")
    print("1. Use the API keys above to authenticate API requests")
    print("2. Start the API server: python api.py")
    print("3. Test the API: python test_api.py")
    print("4. View API docs: http://localhost:8000/docs")


if __name__ == "__main__":
    main()
