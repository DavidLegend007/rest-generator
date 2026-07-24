"""
templates.py — Template code generator strings for rest-generator (DevForge #16)
"""

def generate_fastapi_main(name: str, has_auth: bool) -> str:
    auth_import = "from app.routers import auth, items" if has_auth else "from app.routers import items"
    auth_include = "app.include_router(auth.router, prefix='/api/auth', tags=['Authentication'])\n" if has_auth else ""

    return f'''import uvicorn
from fastapi import FastAPI
from app.database import engine, Base
{auth_import}

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="{name.title()} REST API",
    description="Production-ready REST API generated with DevForge rest-generator",
    version="1.0.0",
)

{auth_include}app.include_router(items.router, prefix="/api/items", tags=["Items"])

@app.get("/")
def root():
    return {{"message": "Welcome to {name.title()} REST API", "docs": "/docs"}}

@app.get("/health")
def health_check():
    return {{"status": "ok", "app": "{name}"}}

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
'''

def generate_database_py(db_type: str) -> str:
    db_url = "sqlite:///./app.db" if db_type == "sqlite" else "postgresql://user:password@localhost:5432/appdb"
    connect_args = '{"check_same_thread": False}' if db_type == "sqlite" else "{}"

    return f'''from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

SQLALCHEMY_DATABASE_URL = "{db_url}"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={connect_args}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
'''

def generate_models_py() -> str:
    return '''from sqlalchemy import Column, Integer, String, Boolean, DateTime
from datetime import datetime
from app.database import Base

class Item(Base):
    __tablename__ = "items"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True, nullable=False)
    description = Column(String, nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
'''

def generate_schemas_py() -> str:
    return '''from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import datetime

class ItemBase(BaseModel):
    title: str
    description: Optional[str] = None
    is_active: Optional[bool] = True

class ItemCreate(ItemBase):
    pass

class ItemResponse(ItemBase):
    id: int
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)

class UserCreate(BaseModel):
    username: str
    email: str
    password: str

class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    is_active: bool
    model_config = ConfigDict(from_attributes=True)

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
'''

def generate_router_items() -> str:
    return '''from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app import models, schemas

router = APIRouter()

@router.get("/", response_model=List[schemas.ItemResponse])
def read_items(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    items = db.query(models.Item).offset(skip).limit(limit).all()
    return items

@router.post("/", response_model=schemas.ItemResponse, status_code=status.HTTP_201_CREATED)
def create_item(item: schemas.ItemCreate, db: Session = Depends(get_db)):
    db_item = models.Item(**item.model_dump())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

@router.get("/{item_id}", response_model=schemas.ItemResponse)
def read_item(item_id: int, db: Session = Depends(get_db)):
    db_item = db.query(models.Item).filter(models.Item.id == item_id).first()
    if db_item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return db_item
'''

def generate_dockerfile(name: str) -> str:
    return f'''FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
'''

def generate_docker_compose(name: str) -> str:
    return f'''version: '3.8'

services:
  api:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=sqlite:///./app.db
'''

def generate_requirements(framework: str, db_type: str) -> str:
    reqs = ["fastapi>=0.100.0", "uvicorn>=0.22.0", "sqlalchemy>=2.0.0", "pydantic>=2.0.0", "pytest>=7.0.0", "httpx>=0.24.0"]
    if db_type == "postgresql":
        reqs.append("psycopg2-binary>=2.9.0")
    return "\n".join(reqs) + "\n"

def generate_tests_py() -> str:
    return '''import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_read_items():
    response = client.get("/api/items/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
'''
