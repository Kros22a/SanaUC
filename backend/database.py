from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
from dotenv import load_dotenv

load_dotenv()

# Asegurar codificación correcta para Windows
DATABASE_URL = os.getenv("DATABASE_URL")
if DATABASE_URL and 'postgresql' in DATABASE_URL:
    # Agregar parámetros de codificación
    if '?' not in DATABASE_URL:
        DATABASE_URL += '?client_encoding=utf8'
    else:
        DATABASE_URL += '&client_encoding=utf8'

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,  # Verificar conexión antes de usar
    pool_recycle=300,    # Reciclar conexión cada 5 minutos
    echo=False
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
