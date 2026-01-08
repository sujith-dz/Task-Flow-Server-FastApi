from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text, inspect

from app.api import api_router
from app.models.base import Base
from app.db.session import engine
from app.core.config import settings

app = FastAPI()

# CORS
allowed_origins = [
    "http://localhost:5173",
    "https://taskflawappnow.netlify.app",
]
if settings.CLIENT_URL:
    allowed_origins.append(settings.CLIENT_URL)

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
async def startup_event():
    """Add missing columns to database if they don't exist"""
    try:
        with engine.connect() as conn:
            # Check if imageUrl column exists
            inspector = inspect(engine)
            columns = [col['name'] for col in inspector.get_columns('users')]
            
            if 'imageUrl' not in columns:
                print("⚠️  Adding missing 'imageUrl' column to users table...")
                with conn.begin():
                    conn.execute(text('ALTER TABLE users ADD COLUMN "imageUrl" VARCHAR'))
                print("✅ Successfully added 'imageUrl' column")
    except Exception as e:
        print(f"⚠️  Database migration check failed: {str(e)}")


app.include_router(api_router, prefix="/auth")

@app.get("/")
def root():
    return {"message": "Welcome to server"}

@app.get("/health")
def health_check():
    db_status = "disconnected"
    db_error = None
    db_url_preview = None
    
    try:
        # Show masked DATABASE_URL for debugging (hide password)
        db_url = settings.DATABASE_URL
        if db_url:
            # Mask password in URL for security
            if '@' in db_url:
                parts = db_url.split('@')
                if ':' in parts[0]:
                    user_pass = parts[0].split(':')
                    if len(user_pass) == 2:
                        db_url_preview = f"{user_pass[0]}:****@{parts[1]}"
                    else:
                        db_url_preview = "****"
                else:
                    db_url_preview = "****"
            else:
                db_url_preview = db_url[:50] + "..." if len(db_url) > 50 else db_url
        
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
            db_status = "connected"
    except Exception as e:
        db_status = "disconnected"
        db_error = str(e)
    
    response = {
        "status": "ok",
        "db_status": db_status,
        "version": "1.0.0"
    }
    
    if db_error:
        response["db_error"] = db_error
    if db_url_preview:
        response["db_url"] = db_url_preview
    
    return response