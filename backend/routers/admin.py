from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from crud import get_users, get_appointments
from dependencies import get_current_user
from schemas import UserOut, AppointmentOut

router = APIRouter(prefix="/admin", tags=["Administración"])

@router.get("/users", response_model=list[UserOut])
def get_all_users(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    if current_user.rol != "admin":
        raise HTTPException(status_code=403, detail="No autorizado")
    
    return get_users(db, skip=skip, limit=limit)

@router.get("/appointments", response_model=list[AppointmentOut])
def get_all_appointments(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    if current_user.rol != "admin":
        raise HTTPException(status_code=403, detail="No autorizado")
    
    return get_appointments(db, skip=skip, limit=limit)

@router.get("/dashboard")
def get_dashboard_stats(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    if current_user.rol != "admin":
        raise HTTPException(status_code=403, detail="No autorizado")
    
    from crud import get_appointment_stats
    stats = get_appointment_stats(db)
    
    # Agregar más estadísticas
    total_users = db.query(get_users.__annotations__['return'].__args__[0]).count()
    
    return {
        **stats,
        "total_users": total_users
    }
