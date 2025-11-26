from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from crud import get_appointment_stats
from utils.excel_export import export_appointments_to_excel
from dependencies import get_current_user

router = APIRouter(prefix="/reports", tags=["Reportes"])

@router.get("/stats")
def get_statistics(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    if current_user.rol not in ["admin", "operador"]:
        raise HTTPException(status_code=403, detail="No autorizado")
    
    return get_appointment_stats(db)

@router.get("/export")
def export_report(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    if current_user.rol not in ["admin", "operador"]:
        raise HTTPException(status_code=403, detail="No autorizado")
    
    try:
        filename = export_appointments_to_excel(db)
        return {
            "message": "Reporte generado exitosamente",
            "filename": filename
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al generar el reporte: {str(e)}")
