from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from crud import get_specialties, get_specialty, create_specialty, update_specialty
from schemas import SpecialtyCreate, SpecialtyOut, SpecialtyUpdate
from dependencies import get_current_user

router = APIRouter(prefix="/specialties", tags=["Especialidades"])

@router.get("/", response_model=List[SpecialtyOut])
def read_specialties(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    specialties = get_specialties(db, skip=skip, limit=limit)
    return specialties

@router.get("/{specialty_id}", response_model=SpecialtyOut)
def read_specialty(specialty_id: int, db: Session = Depends(get_db)):
    db_specialty = get_specialty(db, specialty_id=specialty_id)
    if db_specialty is None:
        raise HTTPException(status_code=404, detail="Especialidad no encontrada")
    return db_specialty

@router.post("/", response_model=SpecialtyOut, status_code=201)
def create_specialty_endpoint(
    specialty: SpecialtyCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    if current_user.rol != "admin":
        raise HTTPException(status_code=403, detail="No autorizado")
    
    # Verificar si ya existe
    existing = db.query(get_specialty.__annotations__['return'].__args__[0]).filter(
        get_specialty.__annotations__['return'].__args__[0].nombre == specialty.nombre
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="Especialidad ya existe")
    
    return create_specialty(db=db, specialty=specialty)

@router.put("/{specialty_id}", response_model=SpecialtyOut)
def update_specialty_endpoint(
    specialty_id: int,
    specialty_update: SpecialtyUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    if current_user.rol != "admin":
        raise HTTPException(status_code=403, detail="No autorizado")
    
    db_specialty = update_specialty(db, specialty_id=specialty_id, specialty_data=specialty_update)
    if db_specialty is None:
        raise HTTPException(status_code=404, detail="Especialidad no encontrada")
    return db_specialty
