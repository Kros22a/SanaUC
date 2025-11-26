from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base
from routers import auth, users, appointments, specialties, reports, admin

# Crear tablas
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="SanaUC API",
    description="Sistema de gestión de consultas médicas universitarias",
    version="1.0.0"
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir routers
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(appointments.router)
app.include_router(specialties.router)
app.include_router(reports.router)
app.include_router(admin.router)

@app.get("/")
def root():
    return {"message": "Bienvenido a SanaUC API"}

@app.get("/health")
def health_check():
    return {"status": "ok", "message": "Sistema operativo"}
