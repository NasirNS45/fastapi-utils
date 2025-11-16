from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from .database import SessionLocal, engine, Base
from .crud import create_user

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="FastAPI Utils Example")

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# API endpoint to create a new user
@app.post("/users/")
def create_new_user(username: str, email: str, db: Session = Depends(get_db)):
    """
    Create a new user safely using safe_db_commit.
    Returns user info if successful, raises HTTPException on error.
    """
    try:
        user = create_user(db, username, email)
        return {"id": user.id, "username": user.username, "email": user.email}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

# Health check endpoint
@app.get("/health")
def health_check():
    return {"status": "ok"}
