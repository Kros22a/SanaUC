from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from crud import (
    get_appointments, get_appointment, create_appointment, 
    update_appointment, delete_appointment, get_appointments_by_user
)
from schemas import AppointmentCreate, AppointmentOut, AppointmentUpdate
from dependencies import get_current_user

router = APIRouter(prefix="/appointments", tags=["Reservas"])

@router.get("/", response_model=List[AppointmentOut])
def read_appointments(
    skip: int = 0, 
    limit: int = 100, 
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    if current_user.rol == "admin":
        appointments = get_appointments(db, skip=skip, limit=limit)
    else:
        appointments = get_appointments_by_user(db, user_id=current_user.id)
    return appointments

@router.get("/{appointment_id}", response_model=AppointmentOut)
def read_appointment(
    appointment_id: int, 
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    db_appointment = get_appointment(db, appointment_id=appointment_id)
    if db_appointment is None:
        raise HTTPException(status_code=404, detail="Reserva no encontrada")
    
    if current_user.rol != "admin" and db_appointment.usuario_id != current_user.id:
        raise HTTPException(status_code=403, detail="No autorizado")
    
    return db_appointment

@router.post("/", response_model=AppointmentOut, status_code=201)
def create_appointment_endpoint(
    appointment: AppointmentCreate, 
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    # Verificar que el usuario exista
    from crud import get_user
    user = get_user(db, appointment.usuario_id)
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    
    # Verificar que la especialidad exista
    from crud import get_specialty
    specialty = get_specialty(db, appointment.especialidad_id)
    if not specialty:
        raise HTTPException(status_code=404, detail="Especialidad no encontrada")
    
    return create_appointment(db=db, appointment=appointment)

@router.put("/{appointment_id}", response_model=AppointmentOut)
def update_appointment_endpoint(
    appointment_id: int,
    appointment_update: AppointmentUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    db_appointment = get_appointment(db, appointment_id=appointment_id)
    if db_appointment is None:
        raise HTTPException(status_code=404, detail="Reserva no encontrada")
    
    if current_user.rol != "admin" and db_appointment.usuario_id != current_user.id:
        raise HTTPException(status_code=403, detail="No autorizado")
    
    return update_appointment(db, appointment_id=appointment_id, appointment_data=appointment_update)

@router.delete("/{appointment_id}")
def delete_appointment_endpoint(
    appointment_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    db_appointment = get_appointment(db, appointment_id=appointment_id)
    if db_appointment is None:
        raise HTTPException(status_code=404, detail="Reserva no encontrada")
    
    if current_user.rol != "admin" and db_appointment.usuario_id != current_user.id:
        raise HTTPException(status_code=403, detail="No autorizado")
    
    delete_appointment(db, appointment_id=appointment_id)
    return {"message": "Reserva eliminada exitosamente"}
